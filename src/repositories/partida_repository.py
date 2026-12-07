from datetime import datetime
from typing import Optional
from src.repositories.base_repository import BaseRepository


class PartidaRepository(BaseRepository):
    def criar_partida(
        self,
        data_hora: datetime,
        status_partida: str,
        id_fase: int,
        id_time_mandante: int,
        id_time_visitante: int,
        id_estadio: int,
    ) -> int:
        query = """
            INSERT INTO PARTIDA (
                data_hora, status_partida, id_fase,
                id_time_mandante, id_time_visitante, id_estadio
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        return self.execute_write(
            query,
            (data_hora, status_partida, id_fase, id_time_mandante, id_time_visitante, id_estadio),
        )

    def listar_partidas(self) -> list[dict]:
        query = """
            SELECT
                p.id_partida,
                p.data_hora,
                tm.nome_fantasia AS mandante,
                p.placar_mandante,
                p.placar_visitante,
                tv.nome_fantasia AS visitante,
                p.status_partida,
                f.nome AS fase,
                CONCAT(e.cidade, ' - ', e.estado) AS estadio
            FROM PARTIDA p
            INNER JOIN TIME tm ON p.id_time_mandante = tm.id_time
            INNER JOIN TIME tv ON p.id_time_visitante = tv.id_time
            INNER JOIN FASE f ON p.id_fase = f.id_fase
            INNER JOIN ESTADIO e ON p.id_estadio = e.id_estadio
            ORDER BY p.data_hora DESC
        """
        return self.fetch_all(query)

    def registrar_gol(
        self,
        id_partida: int,
        id_jogador_autor: int,
        minuto: str,
        tipo: str = "Normal",
        id_jogador_assistente: Optional[int] = None,
    ) -> int:
        """Insere um gol na tabela GOL; o trigger trg_atualiza_placar_gol atualiza PARTIDA automaticamente."""
        query = """
            INSERT INTO GOL (minuto, tipo, id_partida, id_jogador_autor, id_jogador_assistente)
            VALUES (%s, %s, %s, %s, %s)
        """
        return self.execute_write(
            query, (minuto, tipo, id_partida, id_jogador_autor, id_jogador_assistente)
        )

    def listar_gols_partida(self, id_partida: int) -> list[dict]:
        query = """
            SELECT
                g.id_gol,
                g.minuto,
                g.tipo,
                ja.nome_conhecido AS autor,
                jass.nome_conhecido AS assistente
            FROM GOL g
            INNER JOIN JOGADOR ja ON g.id_jogador_autor = ja.id_jogador
            LEFT JOIN JOGADOR jass ON g.id_jogador_assistente = jass.id_jogador
            WHERE g.id_partida = %s
            ORDER BY CAST(REGEXP_SUBSTR(g.minuto, '^[0-9]+') AS UNSIGNED)
        """
        return self.fetch_all(query, (id_partida,))

    def excluir_partida(self, id_partida: int) -> int:
        query = "DELETE FROM PARTIDA WHERE id_partida = %s"
        return self.execute_write(query, (id_partida,))