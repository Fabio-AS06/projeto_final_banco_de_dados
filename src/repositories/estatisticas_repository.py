"""Consultas agregadas que alimentam o painel (dashboard) do sistema."""

from src.repositories.base_repository import BaseRepository


class EstatisticasRepository(BaseRepository):
    def resumo_geral(self) -> dict:
        """KPIs gerais do campeonato em uma única ida ao banco."""
        query = """
            SELECT
                (SELECT COUNT(*) FROM TIME) AS total_times,
                (SELECT COUNT(*) FROM JOGADOR) AS total_jogadores,
                (SELECT COUNT(*) FROM PARTIDA) AS total_partidas,
                (SELECT COUNT(*) FROM GOL) AS total_gols,
                (SELECT COUNT(*) FROM CARTAO) AS total_cartoes,
                (SELECT COUNT(*) FROM CONTRATO_JOGADOR
                  WHERE status_contrato_jogador = 'Ativo') AS contratos_ativos,
                ROUND(
                    (SELECT COALESCE(SUM(placar_mandante + placar_visitante), 0)
                       FROM PARTIDA)
                    / NULLIF((SELECT COUNT(*) FROM PARTIDA), 0),
                    2
                ) AS media_gols_partida
        """
        return self.fetch_one(query) or {}

    def top_artilheiros(self, limite: int = 10) -> list[dict]:
        query = """
            SELECT
                j.id_jogador,
                j.nome_conhecido AS jogador,
                j.posicao_principal AS posicao,
                CAST(SUM(a.total_gols) AS UNSIGNED) AS gols
            FROM vw_artilharia a
            INNER JOIN JOGADOR j ON a.id_jogador = j.id_jogador
            GROUP BY j.id_jogador, j.nome_conhecido, j.posicao_principal
            ORDER BY gols DESC, jogador
            LIMIT %s
        """
        return self.fetch_all(query, (limite,))

    def gols_por_time(self) -> list[dict]:
        """Gols marcados por time, somando partidas como mandante e visitante."""
        query = """
            SELECT time, CAST(SUM(gols) AS UNSIGNED) AS gols
            FROM (
                SELECT tm.nome_fantasia AS time,
                       COALESCE(p.placar_mandante, 0) AS gols
                FROM PARTIDA p
                INNER JOIN TIME tm ON p.id_time_mandante = tm.id_time

                UNION ALL

                SELECT tv.nome_fantasia AS time,
                       COALESCE(p.placar_visitante, 0) AS gols
                FROM PARTIDA p
                INNER JOIN TIME tv ON p.id_time_visitante = tv.id_time
            ) AS gols_por_time
            GROUP BY time
            ORDER BY gols DESC, time
        """
        return self.fetch_all(query)

    def gols_por_tipo(self) -> list[dict]:
        query = """
            SELECT COALESCE(NULLIF(tipo, ''), 'Não informado') AS tipo,
                   COUNT(*) AS gols
            FROM GOL
            GROUP BY tipo
            ORDER BY gols DESC, tipo
        """
        return self.fetch_all(query)

    def cartoes_por_jogador(self, limite: int = 10) -> list[dict]:
        query = """
            SELECT j.nome_conhecido AS jogador, COUNT(*) AS cartoes
            FROM CARTAO ca
            INNER JOIN JOGADOR j ON ca.id_jogador = j.id_jogador
            GROUP BY j.id_jogador, j.nome_conhecido
            ORDER BY cartoes DESC, jogador
            LIMIT %s
        """
        return self.fetch_all(query, (limite,))

    def partidas_por_status(self) -> list[dict]:
        query = """
            SELECT COALESCE(NULLIF(status_partida, ''), 'Não informado') AS status,
                   COUNT(*) AS total
            FROM PARTIDA
            GROUP BY status_partida
            ORDER BY total DESC, status
        """
        return self.fetch_all(query)

    def ultimas_partidas(self, limite: int = 10) -> list[dict]:
        query = """
            SELECT
                data_hora,
                competicao,
                time_mandante AS mandante,
                CONCAT(placar_mandante, ' x ', placar_visitante) AS placar,
                time_visitante AS visitante,
                status_partida
            FROM vw_resumo_partidas
            ORDER BY data_hora DESC
            LIMIT %s
        """
        return self.fetch_all(query, (limite,))
