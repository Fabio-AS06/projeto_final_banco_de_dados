USE campeonato;

-- 1. ENTIDADES INDEPENDENTES (Sem chaves estrangeiras)

INSERT INTO COMPETICAO (tipo_formato, organizacao, nome) VALUES
('Pontos Corridos', 'CBF', 'Campeonato Brasileiro Série A'),
('Pontos Corridos', 'CBF', 'Campeonato Brasileiro Série B'),
('Mata-mata', 'CBF', 'Copa do Brasil'),
('Grupos e Mata-mata', 'CONMEBOL', 'Copa Libertadores da América'),
('Grupos e Mata-mata', 'CONMEBOL', 'Copa Sul-Americana'),
('Jogo Único', 'CBF', 'Supercopa do Brasil'),
('Jogo Único', 'CONMEBOL', 'Recopa Sul-Americana'),
('Grupos e Mata-mata', 'FERJ', 'Campeonato Carioca'),
('Grupos e Mata-mata', 'FPF', 'Campeonato Paulista'),
('Grupos e Mata-mata', 'FGF', 'Campeonato Gaúcho');

INSERT INTO TIME (nome_fantasia, data_fundacao, estado_pais, nome_oficial, cidade, sigla) VALUES
('Flamengo', '1895-11-17', 'RJ - Brasil', 'CR Flamengo', 'Rio de Janeiro', 'FLA'),
('Palmeiras', '1914-08-26', 'SP - Brasil', 'SE Palmeiras', 'São Paulo', 'PAL'),
('São Paulo', '1930-01-25', 'SP - Brasil', 'São Paulo FC', 'São Paulo', 'SAO'),
('Corinthians', '1910-09-01', 'SP - Brasil', 'SC Corinthians Paulista', 'São Paulo', 'COR'),
('Grêmio', '1903-09-15', 'RS - Brasil', 'Grêmio FBPA', 'Porto Alegre', 'GRE'),
('Internacional', '1909-04-04', 'RS - Brasil', 'SC Internacional', 'Porto Alegre', 'INT'),
('Atlético-MG', '1908-03-25', 'MG - Brasil', 'Clube Atlético Mineiro', 'Belo Horizonte', 'CAM'),
('Cruzeiro', '1921-01-02', 'MG - Brasil', 'Cruzeiro EC', 'Belo Horizonte', 'CRU'),
('Botafogo', '1904-08-12', 'RJ - Brasil', 'Botafogo FR', 'Rio de Janeiro', 'BOT'),
('Vasco da Gama', '1898-08-21', 'RJ - Brasil', 'CR Vasco da Gama', 'Rio de Janeiro', 'VAS'),
('Fluminense', '1902-07-21', 'RJ - Brasil', 'Fluminense FC', 'Rio de Janeiro', 'FLU'),
('Bahia', '1931-01-01', 'BA - Brasil', 'EC Bahia', 'Salvador', 'BAH');

INSERT INTO ESTADIO (cidade, tipo_gramado, estado, capacidade_maxima) VALUES
('Rio de Janeiro', 'Híbrido', 'RJ', 78838),
('São Paulo', 'Sintético', 'SP', 43713),
('São Paulo', 'Natural', 'SP', 66795),
('São Paulo', 'Híbrido', 'SP', 48905),
('Porto Alegre', 'Natural', 'RS', 55662),
('Porto Alegre', 'Natural', 'RS', 50842),
('Belo Horizonte', 'Natural', 'MG', 46000),
('Belo Horizonte', 'Natural', 'MG', 61927),
('Rio de Janeiro', 'Sintético', 'RJ', 44661),
('Salvador', 'Natural', 'BA', 47907);

INSERT INTO TECNICO (nome, nacionalidade, licenca_formacao, data_nascimento) VALUES
('Filipe Luís Kasmirski', 'Brasileira', 'CBF Licença A', '1985-08-09 00:00:00'),
('Abel Fernando Moreira Ferreira', 'Portuguesa', 'UEFA Pro', '1978-12-22 00:00:00'),
('Luis Francisco Zubeldía', 'Argentina', 'CONMEBOL Pro', '1981-01-13 00:00:00'),
('Ramón Ángel Díaz', 'Argentina', 'CONMEBOL Pro', '1959-08-29 00:00:00'),
('Renato Portaluppi', 'Brasileira', 'CBF Licença Pro', '1962-09-09 00:00:00'),
('Roger Machado Marques', 'Brasileira', 'CBF Licença Pro', '1975-04-25 00:00:00'),
('Gabriel Alejandro Milito', 'Argentina', 'CONMEBOL Pro', '1980-09-07 00:00:00'),
('Fernando Diniz Silva', 'Brasileira', 'CBF Licença Pro', '1974-03-27 00:00:00'),
('Artur Jorge Torres Gomes', 'Portuguesa', 'UEFA Pro', '1972-01-01 00:00:00'),
('Rogério Mücke Ceni', 'Brasileira', 'CBF Licença Pro', '1973-01-22 00:00:00');

INSERT INTO JOGADOR (pe_preferencial, posicao_principal, nacionalidade, nome_completo, nome_conhecido, data_nascimento, altura_cm, foto) VALUES
('Direito', 'Atacante', 'Brasileira', 'Pedro Guilherme Abreu dos Santos', 'Pedro', '1997-06-20', 185, NULL),
('Direito', 'Meia', 'Uruguaia', 'Giorgian Daniel De Arrascaeta Benedetti', 'Arrascaeta', '1994-06-01', 174, NULL),
('Esquerdo', 'Atacante', 'Brasileira', 'Estêvão Willian Almeida de Oliveira Gonçalves', 'Estêvão', '2007-04-24', 176, NULL),
('Esquerdo', 'Meia', 'Brasileira', 'Raphael Cavalcante Veiga', 'Raphael Veiga', '1995-06-19', 178, NULL),
('Direito', 'Meia', 'Brasileira', 'Lucas Rodrigues Moura da Silva', 'Lucas Moura', '1992-08-13', 172, NULL),
('Direito', 'Atacante', 'Argentina', 'Jonathan Calleri', 'Calleri', '1993-09-23', 181, NULL),
('Direito', 'Atacante', 'Brasileira', 'Yuri Alberto Monteiro da Silva', 'Yuri Alberto', '2001-03-18', 182, NULL),
('Esquerdo', 'Meia', 'Argentina', 'Rodrigo Garro', 'Rodrigo Garro', '1998-01-04', 174, NULL),
('Direito', 'Atacante', 'Dinamarquesa', 'Martin Christensen Braithwaite', 'Braithwaite', '1991-06-05', 177, NULL),
('Direito', 'Meia', 'Brasileira', 'Alan Patrick Lourenço', 'Alan Patrick', '1991-05-13', 177, NULL),
('Esquerdo', 'Atacante', 'Brasileira', 'Givanildo Vieira de Sousa', 'Hulk', '1986-07-25', 180, NULL),
('Esquerdo', 'Meia', 'Brasileira', 'Matheus Fellipe Costa Pereira', 'Matheus Pereira', '1996-05-05', 175, NULL),
('Esquerdo', 'Atacante', 'Brasileira', 'Luiz Henrique André Rosa da Silva', 'Luiz Henrique', '2001-01-02', 182, NULL),
('Direito', 'Atacante', 'Argentina', 'Pablo Ezequiel Vegetti Pfaffen', 'Vegetti', '1988-10-15', 187, NULL),
('Direito', 'Meia', 'Colombiana', 'Jhon Adolfo Arias Andrade', 'Jhon Arias', '1997-09-21', 168, NULL),
('Esquerdo', 'Meia', 'Brasileira', 'Everton Augusto de Barros Ribeiro', 'Everton Ribeiro', '1989-04-10', 174, NULL);

INSERT INTO ARBITRO (nome, data_nascimento, nacionalidade, categoria_federacao) VALUES
('Wilton Pereira Sampaio', '1981-12-28', 'Brasileira', 'FIFA'),
('Raphael Claus', '1979-09-06', 'Brasileira', 'FIFA'),
('Anderson Daronco', '1981-01-05', 'Brasileira', 'FIFA'),
('Ramon Abatti Abel', '1989-09-18', 'Brasileira', 'FIFA'),
('Bráulio da Silva Machado', '1979-05-20', 'Brasileira', 'FIFA'),
('Flávio Rodrigues de Souza', '1980-03-10', 'Brasileira', 'FIFA'),
('Edina Alves Batista', '1980-01-10', 'Brasileira', 'FIFA'),
('Bruno Arleu de Araújo', '1983-01-03', 'Brasileira', 'FIFA'),
('Paulo Cesar Zanovelli', '1990-02-01', 'Brasileira', 'FIFA'),
('Rodrigo José Pereira de Lima', '1986-10-14', 'Brasileira', 'FIFA');

-- 2. EDIÇÕES, FASES E CONTRATOS

INSERT INTO EDICAO (data_inicio, data_fim, ano, id_competicao, id_time_campeao, id_time_vice_campeao) VALUES
('2025-04-12', '2025-12-07', 2025, 1, 9, 2),
('2026-04-11', '2026-12-06', 2026, 1, NULL, NULL),
('2025-04-18', '2025-11-22', 2025, 2, 8, 12),
('2025-02-19', '2025-11-09', 2025, 3, 1, 7),
('2026-02-18', '2026-11-08', 2026, 3, NULL, NULL),
('2025-02-05', '2025-11-29', 2025, 4, 9, 7),
('2026-02-04', '2026-11-28', 2026, 4, NULL, NULL),
('2025-03-05', '2025-11-22', 2025, 5, 8, 4),
('2026-02-01', '2026-02-01', 2026, 6, 1, 9),
('2025-01-15', '2025-03-30', 2025, 8, 1, 11);

INSERT INTO FASE (nome, ordem, tipo_disputa, id_edicao) VALUES
('Turno Único - Rodada 1', 1, 'Pontos Corridos', 2),
('Turno Único - Rodada 2', 2, 'Pontos Corridos', 2),
('Fase de Grupos', 1, 'Grupos', 7),
('Oitavas de Final', 2, 'Mata-mata', 7),
('Quartas de Final', 3, 'Mata-mata', 7),
('Semifinal', 4, 'Mata-mata', 7),
('Final', 5, 'Jogo Único', 7),
('Terceira Fase', 1, 'Mata-mata', 5),
('Quartas de Final', 2, 'Mata-mata', 5),
('Final', 1, 'Jogo Único', 9);

-- Contratos dos 16 jogadores com seus respectivos times (1..12) + 2 contratos encerrados
INSERT INTO CONTRATO_JOGADOR (status_contrato_jogador, data_fim, data_inicio, numero_camisa, tipo_vinculo, id_time, id_jogador) VALUES
('Ativo', NULL, '2020-01-23 00:00:00', 9, 'Definitivo', 1, 1),
('Ativo', NULL, '2019-01-12 00:00:00', 14, 'Definitivo', 1, 2),
('Ativo', NULL, '2024-04-25 00:00:00', 41, 'Definitivo', 2, 3),
('Ativo', NULL, '2020-03-04 00:00:00', 23, 'Definitivo', 2, 4),
('Ativo', NULL, '2023-08-02 00:00:00', 7, 'Definitivo', 3, 5),
('Ativo', NULL, '2021-08-30 00:00:00', 9, 'Definitivo', 3, 6),
('Ativo', NULL, '2022-06-29 00:00:00', 9, 'Definitivo', 4, 7),
('Ativo', NULL, '2024-01-02 00:00:00', 10, 'Definitivo', 4, 8),
('Ativo', NULL, '2024-07-31 00:00:00', 22, 'Definitivo', 5, 9),
('Ativo', NULL, '2022-04-12 00:00:00', 10, 'Definitivo', 6, 10),
('Ativo', NULL, '2021-01-29 00:00:00', 7, 'Definitivo', 7, 11),
('Ativo', NULL, '2023-07-24 00:00:00', 10, 'Definitivo', 8, 12),
('Ativo', NULL, '2024-02-01 00:00:00', 7, 'Definitivo', 9, 13),
('Ativo', NULL, '2023-08-04 00:00:00', 99, 'Definitivo', 10, 14),
('Ativo', NULL, '2021-08-18 00:00:00', 21, 'Definitivo', 11, 15),
('Ativo', NULL, '2024-01-06 00:00:00', 10, 'Definitivo', 12, 16),
('Encerrado', '2023-12-31 00:00:00', '2017-06-05 00:00:00', 7, 'Definitivo', 1, 16),
('Encerrado', '2019-12-31 00:00:00', '2019-06-28 00:00:00', 21, 'Empréstimo', 11, 1);

INSERT INTO CONTRATO_TECNICO (status_contrato_tecnico, data_fim, data_inicio, tipo_vinculo, id_time, id_tecnico) VALUES
('Ativo', NULL, '2024-09-30 00:00:00', 'CLT', 1, 1),
('Ativo', NULL, '2020-11-04 00:00:00', 'CLT', 2, 2),
('Ativo', NULL, '2024-04-20 00:00:00', 'CLT', 3, 3),
('Ativo', NULL, '2024-07-10 00:00:00', 'CLT', 4, 4),
('Ativo', NULL, '2022-09-02 00:00:00', 'CLT', 5, 5),
('Ativo', NULL, '2024-07-18 00:00:00', 'CLT', 6, 6),
('Ativo', NULL, '2024-03-24 00:00:00', 'CLT', 7, 7),
('Ativo', NULL, '2024-09-23 00:00:00', 'CLT', 8, 8),
('Ativo', NULL, '2024-04-05 00:00:00', 'CLT', 9, 9),
('Ativo', NULL, '2023-09-09 00:00:00', 'CLT', 12, 10);

-- 3. PARTIDAS, GOLS (DISPARAM O TRIGGER), CARTÕES, PREMIAÇÕES E ESCALAÇÕES

-- Os placares iniciam em 0 e são incrementados automaticamente pelo TRIGGER ao inserir os GOLS abaixo
INSERT INTO PARTIDA (data_hora, placar_penaltis_visitante, placar_penaltis_mandante, placar_visitante, placar_mandante, status_partida, id_fase, id_time_mandante, id_time_visitante, id_estadio) VALUES
('2026-04-11 16:00:00', 0, 0, 0, 0, 'Finalizada', 1, 1, 2, 1),   -- Partida 1: FLA x PAL
('2026-04-11 18:30:00', 0, 0, 0, 0, 'Finalizada', 1, 3, 4, 3),   -- Partida 2: SAO x COR
('2026-04-12 16:00:00', 0, 0, 0, 0, 'Finalizada', 1, 5, 6, 5),   -- Partida 3: GRE x INT
('2026-04-12 16:00:00', 0, 0, 0, 0, 'Finalizada', 1, 7, 8, 7),   -- Partida 4: CAM x CRU
('2026-04-12 18:30:00', 0, 0, 0, 0, 'Finalizada', 1, 9, 10, 9),  -- Partida 5: BOT x VAS
('2026-04-12 21:00:00', 0, 0, 0, 0, 'Finalizada', 1, 11, 12, 1), -- Partida 6: FLU x BAH
('2026-04-18 16:00:00', 0, 0, 0, 0, 'Finalizada', 2, 2, 3, 2),   -- Partida 7: PAL x SAO
('2026-04-18 18:30:00', 0, 0, 0, 0, 'Finalizada', 2, 1, 9, 1),   -- Partida 8: FLA x BOT
('2026-04-19 16:00:00', 0, 0, 0, 0, 'Agendada', 2, 4, 5, 4),     -- Partida 9: COR x GRE
('2026-04-19 16:00:00', 0, 0, 0, 0, 'Agendada', 2, 6, 7, 6),     -- Partida 10: INT x CAM
('2026-04-19 18:30:00', 0, 0, 0, 0, 'Agendada', 2, 8, 11, 8),    -- Partida 11: CRU x FLU
('2026-04-19 21:00:00', 0, 0, 0, 0, 'Agendada', 2, 12, 10, 10);  -- Partida 12: BAH x VAS

-- Cada INSERT abaixo aciona trg_atualiza_placar_gol e atualiza PARTIDA automaticamente
INSERT INTO GOL (minuto, tipo, id_partida, id_jogador_autor, id_jogador_assistente) VALUES
('18', 'Normal', 1, 1, 2),       -- Partida 1: Pedro (FLA) -> 1x0
('54', 'Falta', 1, 3, NULL),     -- Partida 1: Estêvão (PAL) -> 1x1
('82', 'Cabeça', 1, 2, 1),       -- Partida 1: Arrascaeta (FLA) -> 2x1
('31', 'Normal', 2, 5, 6),       -- Partida 2: Lucas Moura (SAO) -> 1x0
('76', 'Pênalti', 2, 7, NULL),   -- Partida 2: Yuri Alberto (COR) -> 1x1
('12', 'Normal', 3, 9, NULL),    -- Partida 3: Braithwaite (GRE) -> 1x0
('44', 'Normal', 3, 10, NULL),   -- Partida 3: Alan Patrick (INT) -> 1x1
('89', 'Pênalti', 3, 10, NULL),  -- Partida 3: Alan Patrick (INT) -> 1x2
('27', 'Falta', 4, 11, NULL),    -- Partida 4: Hulk (CAM) -> 1x0
('65', 'Normal', 4, 11, NULL),   -- Partida 4: Hulk (CAM) -> 2x0
('19', 'Normal', 5, 13, NULL),   -- Partida 5: Luiz Henrique (BOT) -> 1x0
('49', 'Cabeça', 5, 14, NULL),   -- Partida 5: Vegetti (VAS) -> 1x1
('90+2', 'Normal', 5, 13, NULL), -- Partida 5: Luiz Henrique (BOT) -> 2x1
('38', 'Normal', 6, 15, NULL),   -- Partida 6: Jhon Arias (FLU) -> 1x0
('71', 'Normal', 6, 16, NULL),   -- Partida 6: Everton Ribeiro (BAH) -> 1x1
('61', 'Normal', 7, 4, 3),       -- Partida 7: Raphael Veiga (PAL) -> 1x0
('45+1', 'Normal', 8, 1, 2);     -- Partida 8: Pedro (FLA) -> 1x0

-- Respeita CHECK (id_jogador IS NOT NULL XOR id_tecnico IS NOT NULL)
INSERT INTO CARTAO (tipo_cartao, minuto, motivo, data_cartao, id_partida, id_jogador, id_tecnico) VALUES
('Amarelo', '22', 'Falta tática', '2026-04-11', 1, 4, NULL),
('Amarelo', '67', 'Reclamação', '2026-04-11', 1, NULL, 2),
('Amarelo', '40', 'Entrada dura', '2026-04-11', 2, 6, NULL),
('Vermelho', '85', 'Segundo amarelo', '2026-04-11', 2, 8, NULL),
('Amarelo', '33', 'Simulação', '2026-04-12', 3, 9, NULL),
('Amarelo', '58', 'Reclamação', '2026-04-12', 3, NULL, 5),
('Amarelo', '50', 'Falta tática', '2026-04-12', 4, 12, NULL),
('Amarelo', '74', 'Cera na reposição', '2026-04-12', 5, 13, NULL),
('Amarelo', '80', 'Entrada dura', '2026-04-12', 5, 14, NULL),
('Amarelo', '29', 'Falta tática', '2026-04-12', 6, 15, NULL),
('Amarelo', '47', 'Mão na bola', '2026-04-18', 7, 5, NULL),
('Amarelo', '88', 'Falta tática', '2026-04-18', 8, 13, NULL);

INSERT INTO PREMIACAO (data_entrega, categoria_premio, id_edicao, id_jogador) VALUES
('2025-12-08', 'Melhor Jogador', 1, 13),
('2025-12-08', 'Artilheiro', 1, 1),
('2025-12-08', 'Revelação', 1, 3),
('2025-12-08', 'Melhor Meia', 1, 8),
('2025-11-10', 'Melhor Jogador', 4, 2),
('2025-11-10', 'Artilheiro', 4, 1),
('2025-11-30', 'Melhor Jogador', 6, 13),
('2025-11-30', 'Melhor Atacante', 6, 11),
('2026-02-01', 'Craque do Jogo', 9, 2),
('2025-03-30', 'Melhor Jogador', 10, 2);

INSERT INTO PARTIDA_ARBITRO (id_partida, id_arbitro, funcao) VALUES
(1, 1, 'Principal'),
(1, 2, 'VAR'),
(2, 3, 'Principal'),
(2, 4, 'VAR'),
(3, 5, 'Principal'),
(3, 6, 'VAR'),
(4, 7, 'Principal'),
(5, 8, 'Principal'),
(6, 9, 'Principal'),
(7, 10, 'Principal'),
(8, 1, 'Principal'),
(9, 2, 'Principal');

INSERT INTO PARTIDA_JOGADOR (id_partida, id_jogador, titular) VALUES
(1, 1, TRUE),
(1, 2, TRUE),
(1, 3, TRUE),
(1, 4, TRUE),
(2, 5, TRUE),
(2, 6, TRUE),
(2, 7, TRUE),
(2, 8, TRUE),
(3, 9, TRUE),
(3, 10, TRUE),
(4, 11, TRUE),
(4, 12, TRUE),
(5, 13, TRUE),
(5, 14, TRUE),
(6, 15, TRUE),
(6, 16, TRUE);

SELECT * FROM vw_resumo_partidas;
SELECT * FROM vw_artilharia;