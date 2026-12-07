from src.repositories.base_repository import BaseRepository

class RelatoriosRepository(BaseRepository):
    def consultar_resumo_partidas(self) -> list[dict]:
        query = "SELECT * FROM vw_resumo_partidas ORDER BY data_hora DESC"
        return self.fetch_all(query)

    def consultar_artilharia(self) -> list[dict]:
        query = "SELECT * FROM vw_artilharia"
        return self.fetch_all(query)