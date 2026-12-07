USE campeonato;

-- 1. VIEWS (Consultas consolidadas para exibição na interface Streamlit)

-- View 1: Resumo completo das partidas (substitui IDs pelos nomes reais)
CREATE OR REPLACE VIEW vw_resumo_partidas AS
SELECT 
    p.id_partida,
    c.nome AS competicao,
    ed.ano AS ano_edicao,
    f.nome AS fase,
    p.data_hora,
    tm.nome_fantasia AS time_mandante,
    tm.sigla AS sigla_mandante,
    COALESCE(p.placar_mandante, 0) AS placar_mandante,
    COALESCE(p.placar_visitante, 0) AS placar_visitante,
    tv.sigla AS sigla_visitante,
    tv.nome_fantasia AS time_visitante,
    p.status_partida,
    CONCAT(e.cidade, ' - ', e.estado) AS local_estadio
FROM PARTIDA p
INNER JOIN FASE f ON p.id_fase = f.id_fase
INNER JOIN EDICAO ed ON f.id_edicao = ed.id_edicao
INNER JOIN COMPETICAO c ON ed.id_competicao = c.id_competicao
INNER JOIN TIME tm ON p.id_time_mandante = tm.id_time
INNER JOIN TIME tv ON p.id_time_visitante = tv.id_time
INNER JOIN ESTADIO e ON p.id_estadio = e.id_estadio;

-- View 2: Ranking de artilharia por competição e edição
CREATE OR REPLACE VIEW vw_artilharia AS
SELECT 
    c.nome AS competicao,
    ed.ano AS ano_edicao,
    j.id_jogador,
    j.nome_conhecido AS jogador,
    j.posicao_principal AS posicao,
    COUNT(g.id_gol) AS total_gols
FROM GOL g
INNER JOIN JOGADOR j ON g.id_jogador_autor = j.id_jogador
INNER JOIN PARTIDA p ON g.id_partida = p.id_partida
INNER JOIN FASE f ON p.id_fase = f.id_fase
INNER JOIN EDICAO ed ON f.id_edicao = ed.id_edicao
INNER JOIN COMPETICAO c ON ed.id_competicao = c.id_competicao
WHERE LOWER(COALESCE(g.tipo, '')) NOT LIKE '%contra%'
GROUP BY c.nome, ed.ano, j.id_jogador, j.nome_conhecido, j.posicao_principal
ORDER BY total_gols DESC;

-- 2. PROCEDURE (Transferência de jogador: encerra contrato atual e cria novo)

DROP PROCEDURE IF EXISTS sp_transferir_jogador;

DELIMITER //

CREATE PROCEDURE sp_transferir_jogador(
    IN p_id_jogador INT,
    IN p_id_novo_time INT,
    IN p_numero_camisa INT,
    IN p_tipo_vinculo VARCHAR(20)
)
BEGIN
    -- Garante atomicidade: se algo falhar, desfaz todas as alterações
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    -- 1. Encerra qualquer contrato atualmente ativo do jogador
    UPDATE CONTRATO_JOGADOR
    SET status_contrato_jogador = 'Encerrado',
        data_fim = NOW()
    WHERE id_jogador = p_id_jogador
      AND status_contrato_jogador = 'Ativo';

    -- 2. Registra o novo contrato ativo no time de destino
    INSERT INTO CONTRATO_JOGADOR (
        status_contrato_jogador,
        data_inicio,
        data_fim,
        numero_camisa,
        tipo_vinculo,
        id_time,
        id_jogador
    ) VALUES (
        'Ativo',
        NOW(),
        NULL,
        p_numero_camisa,
        p_tipo_vinculo,
        p_id_novo_time,
        p_id_jogador
    );

    COMMIT;
END //

DELIMITER ;

-- 3. TRIGGER (Atualiza automaticamente o placar da PARTIDA ao inserir um GOL)

DROP TRIGGER IF EXISTS trg_atualiza_placar_gol;

DELIMITER //

CREATE TRIGGER trg_atualiza_placar_gol
AFTER INSERT ON GOL
FOR EACH ROW
BEGIN
    DECLARE v_id_mandante INT;
    DECLARE v_id_visitante INT;
    DECLARE v_id_time_autor INT;

    -- Descobre quem são os times mandante e visitante da partida do gol
    SELECT id_time_mandante, id_time_visitante
      INTO v_id_mandante, v_id_visitante
    FROM PARTIDA
    WHERE id_partida = NEW.id_partida;

    -- Identifica por qual dos dois times da partida o autor do gol atua
    SELECT cj.id_time
      INTO v_id_time_autor
    FROM CONTRATO_JOGADOR cj
    WHERE cj.id_jogador = NEW.id_jogador_autor
      AND cj.id_time IN (v_id_mandante, v_id_visitante)
    ORDER BY (cj.status_contrato_jogador = 'Ativo') DESC, cj.data_inicio DESC
    LIMIT 1;

    -- Atualiza o placar correspondente (inverte se for gol contra)
    IF v_id_time_autor IS NOT NULL THEN
        IF LOWER(COALESCE(NEW.tipo, '')) LIKE '%contra%' THEN
            IF v_id_time_autor = v_id_mandante THEN
                UPDATE PARTIDA
                SET placar_visitante = COALESCE(placar_visitante, 0) + 1
                WHERE id_partida = NEW.id_partida;
            ELSE
                UPDATE PARTIDA
                SET placar_mandante = COALESCE(placar_mandante, 0) + 1
                WHERE id_partida = NEW.id_partida;
            END IF;
        ELSE
            IF v_id_time_autor = v_id_mandante THEN
                UPDATE PARTIDA
                SET placar_mandante = COALESCE(placar_mandante, 0) + 1
                WHERE id_partida = NEW.id_partida;
            ELSE
                UPDATE PARTIDA
                SET placar_visitante = COALESCE(placar_visitante, 0) + 1
                WHERE id_partida = NEW.id_partida;
            END IF;
        END IF;
    END IF;
END //

DELIMITER ;