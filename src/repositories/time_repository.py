from datetime import date
from src.repositories.base_repository import BaseRepository


class TimeRepository(BaseRepository):
    def inserir(
        self,
        nome_fantasia: str,
        nome_oficial: str,
        sigla: str,
        data_fundacao: date,
        cidade: str,
        estado_pais: str,
    ) -> int:
        query = """
            INSERT INTO TIME (nome_fantasia, nome_oficial, sigla, data_fundacao, cidade, estado_pais)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        return self.execute_write(
            query, (nome_fantasia, nome_oficial, sigla.upper(), data_fundacao, cidade, estado_pais)
        )

    def listar_todos(self) -> list[dict]:
        query = "SELECT * FROM TIME ORDER BY nome_fantasia"
        return self.fetch_all(query)

    def atualizar(
        self,
        id_time: int,
        nome_fantasia: str,
        nome_oficial: str,
        sigla: str,
        data_fundacao: date,
        cidade: str,
        estado_pais: str,
    ) -> int:
        query = """
            UPDATE TIME
            SET nome_fantasia = %s, nome_oficial = %s, sigla = %s,
                data_fundacao = %s, cidade = %s, estado_pais = %s
            WHERE id_time = %s
        """
        return self.execute_write(
            query,
            (nome_fantasia, nome_oficial, sigla.upper(), data_fundacao, cidade, estado_pais, id_time),
        )

    def excluir(self, id_time: int) -> int:
        query = "DELETE FROM TIME WHERE id_time = %s"
        return self.execute_write(query, (id_time,))

    def listar_estadios(self) -> list[dict]:
        query = "SELECT * FROM ESTADIO ORDER BY estado, cidade"
        return self.fetch_all(query)

    def listar_fases(self) -> list[dict]:
        query = """
            SELECT f.id_fase, f.nome AS nome_fase, ed.ano, c.nome AS nome_competicao
            FROM FASE f
            INNER JOIN EDICAO ed ON f.id_edicao = ed.id_edicao
            INNER JOIN COMPETICAO c ON ed.id_competicao = c.id_competicao
            ORDER BY ed.ano DESC, c.nome, f.ordem
        """
        return self.fetch_all(query)