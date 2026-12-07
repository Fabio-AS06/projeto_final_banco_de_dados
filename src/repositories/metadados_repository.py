"""Leitura de metadados do banco via ``information_schema``.

Usada pelo explorador de esquema para mostrar tabelas, colunas, chaves
estrangeiras e índices sem depender de ferramentas externas.
"""

import re

from src.repositories.base_repository import BaseRepository

_IDENTIFICADOR_SEGURO = re.compile(r"^[A-Za-z0-9_]+$")


class MetadadosRepository(BaseRepository):
    @staticmethod
    def _validar_identificador(nome: str) -> str:
        if not nome or not _IDENTIFICADOR_SEGURO.fullmatch(nome):
            raise ValueError(f"Identificador inválido: {nome!r}")
        return nome

    def listar_tabelas(self) -> list[dict]:
        query = """
            SELECT
                table_name AS tabela,
                engine AS motor,
                table_rows AS linhas_estimadas,
                table_comment AS comentario
            FROM information_schema.tables
            WHERE table_schema = DATABASE()
              AND table_type = 'BASE TABLE'
            ORDER BY table_name
        """
        return self.fetch_all(query)

    def listar_views(self) -> list[dict]:
        query = """
            SELECT table_name AS view_name
            FROM information_schema.views
            WHERE table_schema = DATABASE()
            ORDER BY table_name
        """
        return self.fetch_all(query)

    def listar_colunas(self, tabela: str) -> list[dict]:
        tabela = self._validar_identificador(tabela)
        query = """
            SELECT
                column_name AS coluna,
                column_type AS tipo,
                is_nullable AS nulo,
                column_key AS chave,
                column_default AS valor_padrao,
                extra AS extra,
                column_comment AS comentario
            FROM information_schema.columns
            WHERE table_schema = DATABASE()
              AND table_name = %s
            ORDER BY ordinal_position
        """
        return self.fetch_all(query, (tabela,))

    def listar_todas_colunas(self) -> list[dict]:
        """Colunas de todas as tabelas em uma única consulta (para o diagrama ER)."""
        query = """
            SELECT
                table_name AS tabela,
                column_name AS coluna,
                column_type AS tipo,
                column_key AS chave
            FROM information_schema.columns
            WHERE table_schema = DATABASE()
            ORDER BY table_name, ordinal_position
        """
        return self.fetch_all(query)

    def listar_relacionamentos(self) -> list[dict]:
        query = """
            SELECT
                kcu.table_name AS tabela,
                kcu.column_name AS coluna,
                kcu.referenced_table_name AS tabela_referenciada,
                kcu.referenced_column_name AS coluna_referenciada,
                kcu.constraint_name AS restricao
            FROM information_schema.key_column_usage kcu
            WHERE kcu.table_schema = DATABASE()
              AND kcu.referenced_table_name IS NOT NULL
            ORDER BY kcu.table_name, kcu.constraint_name, kcu.ordinal_position
        """
        return self.fetch_all(query)

    def listar_indices(self) -> list[dict]:
        query = """
            SELECT
                table_name AS tabela,
                index_name AS indice,
                CASE non_unique WHEN 0 THEN 'Único' ELSE 'Não único' END AS unicidade,
                seq_in_index AS sequencia,
                column_name AS coluna,
                index_type AS tipo
            FROM information_schema.statistics
            WHERE table_schema = DATABASE()
            ORDER BY table_name, index_name, seq_in_index
        """
        return self.fetch_all(query)

    def contar_linhas(self, tabela: str) -> int:
        tabela = self._validar_identificador(tabela)
        row = self.fetch_one(f"SELECT COUNT(*) AS total FROM `{tabela}`")
        return int((row or {}).get("total") or 0)

    def definicao_view(self, view: str) -> str:
        view = self._validar_identificador(view)
        row = self.fetch_one(f"SHOW CREATE VIEW `{view}`")
        return (row or {}).get("Create View", "")

    def previsualizar_view(self, view: str, limite: int = 20) -> list[dict]:
        view = self._validar_identificador(view)
        return self.fetch_all(f"SELECT * FROM `{view}` LIMIT %s", (limite,))
