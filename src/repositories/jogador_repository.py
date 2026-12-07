from datetime import date
from typing import Optional
from src.repositories.base_repository import BaseRepository


class JogadorRepository(BaseRepository):
    def inserir(
        self,
        nome_completo: str,
        nome_conhecido: str,
        posicao_principal: str,
        pe_preferencial: str,
        nacionalidade: str,
        data_nascimento: date,
        altura_cm: int,
        foto: Optional[bytes] = None,
    ) -> int:
        query = """
            INSERT INTO JOGADOR (
                nome_completo, nome_conhecido, posicao_principal,
                pe_preferencial, nacionalidade, data_nascimento, altura_cm, foto
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            nome_completo,
            nome_conhecido,
            posicao_principal,
            pe_preferencial,
            nacionalidade,
            data_nascimento,
            altura_cm,
            foto,
        )
        return self.execute_write(query, params)

    def listar_todos(self) -> list[dict]:
        # Não traz os bytes da foto na listagem geral para manter a tabela rápida
        query = """
            SELECT
                id_jogador,
                nome_conhecido,
                nome_completo,
                posicao_principal,
                pe_preferencial,
                nacionalidade,
                data_nascimento,
                altura_cm,
                (foto IS NOT NULL) AS possui_foto
            FROM JOGADOR
            ORDER BY nome_conhecido
        """
        return self.fetch_all(query)

    def buscar_por_id(self, id_jogador: int) -> dict | None:
        query = "SELECT * FROM JOGADOR WHERE id_jogador = %s"
        row = self.fetch_one(query, (id_jogador,))
        if row and row.get("foto") is not None:
            row["foto"] = bytes(row["foto"])
        return row

    def atualizar(
        self,
        id_jogador: int,
        nome_completo: str,
        nome_conhecido: str,
        posicao_principal: str,
        pe_preferencial: str,
        nacionalidade: str,
        data_nascimento: date,
        altura_cm: int,
        foto: Optional[bytes] = None,
    ) -> int:
        if foto is not None:
            query = """
                UPDATE JOGADOR
                SET nome_completo = %s, nome_conhecido = %s, posicao_principal = %s,
                    pe_preferencial = %s, nacionalidade = %s, data_nascimento = %s,
                    altura_cm = %s, foto = %s
                WHERE id_jogador = %s
            """
            params = (
                nome_completo, nome_conhecido, posicao_principal,
                pe_preferencial, nacionalidade, data_nascimento,
                altura_cm, foto, id_jogador,
            )
        else:
            query = """
                UPDATE JOGADOR
                SET nome_completo = %s, nome_conhecido = %s, posicao_principal = %s,
                    pe_preferencial = %s, nacionalidade = %s, data_nascimento = %s,
                    altura_cm = %s
                WHERE id_jogador = %s
            """
            params = (
                nome_completo, nome_conhecido, posicao_principal,
                pe_preferencial, nacionalidade, data_nascimento,
                altura_cm, id_jogador,
            )
        return self.execute_write(query, params)

    def excluir(self, id_jogador: int) -> int:
        query = "DELETE FROM JOGADOR WHERE id_jogador = %s"
        return self.execute_write(query, (id_jogador,))