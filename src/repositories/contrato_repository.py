from src.repositories.base_repository import BaseRepository


class ContratoRepository(BaseRepository):
    def listar_contratos_jogadores(self, apenas_ativos: bool = False) -> list[dict]:
        query = """
            SELECT
                cj.id_contrato,
                j.id_jogador,
                j.nome_conhecido AS jogador,
                t.id_time,
                t.nome_fantasia AS time,
                cj.numero_camisa,
                cj.tipo_vinculo,
                cj.status_contrato_jogador AS status,
                cj.data_inicio,
                cj.data_fim
            FROM CONTRATO_JOGADOR cj
            INNER JOIN JOGADOR j ON cj.id_jogador = j.id_jogador
            INNER JOIN TIME t ON cj.id_time = t.id_time
        """
        if apenas_ativos:
            query += " WHERE cj.status_contrato_jogador = 'Ativo'"
        query += " ORDER BY cj.status_contrato_jogador ASC, t.nome_fantasia, j.nome_conhecido"
        return self.fetch_all(query)

    def transferir_jogador(
        self,
        id_jogador: int,
        id_novo_time: int,
        numero_camisa: int,
        tipo_vinculo: str = "Definitivo",
    ) -> None:
        """Executa a stored procedure sp_transferir_jogador no MySQL."""
        self.call_procedure(
            "sp_transferir_jogador",
            [id_jogador, id_novo_time, numero_camisa, tipo_vinculo],
        )