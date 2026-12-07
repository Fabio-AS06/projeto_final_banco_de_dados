"""Execução de consultas livres, restrita a leitura, para o Laboratório SQL.

A validação é feita em duas camadas: aqui (antes de enviar ao banco) e no
próprio servidor MySQL, já que o driver não habilita múltiplas instruções.
"""

import re
import time

from src.repositories.base_repository import BaseRepository


class ConsultaNaoPermitida(ValueError):
    """Levantada quando a consulta foge do modo somente leitura."""


class SqlLabRepository(BaseRepository):
    MAX_LINHAS = 500

    _COMANDOS_PERMITIDOS = ("SELECT", "WITH", "SHOW", "DESCRIBE", "DESC", "EXPLAIN")
    _PALAVRAS_BLOQUEADAS = (
        "INSERT",
        "UPDATE",
        "DELETE",
        "REPLACE",
        "DROP",
        "ALTER",
        "TRUNCATE",
        "CREATE",
        "RENAME",
        "GRANT",
        "REVOKE",
        "CALL",
        "SET",
        "USE",
        "LOCK",
        "UNLOCK",
        "LOAD",
        "OUTFILE",
        "DUMPFILE",
        "SLEEP",
        "BENCHMARK",
    )
    _RE_COMENTARIOS = re.compile(r"(/\*.*?\*/|--[^\n]*|#[^\n]*)", re.DOTALL)
    _RE_STRINGS = re.compile(r"('(?:''|\\.|[^'])*'|\"(?:\"\"|\\.|[^\"])*\")")

    @classmethod
    def validar(cls, sql: str) -> str:
        """Valida a consulta e devolve o texto que será executado."""
        if not sql or not sql.strip():
            raise ConsultaNaoPermitida("Digite uma consulta para executar.")

        # Mascara literais antes de remover comentários para não confundir
        # um '#' dentro de uma string com o início de um comentário.
        mascarado = cls._RE_STRINGS.sub("''", sql)
        sem_comentarios = cls._RE_COMENTARIOS.sub(" ", mascarado).strip()
        if not sem_comentarios:
            raise ConsultaNaoPermitida("A consulta contém apenas comentários.")

        if ";" in sem_comentarios.rstrip().rstrip(";"):
            raise ConsultaNaoPermitida(
                "Envie apenas uma instrução por vez (sem ';' no meio da consulta)."
            )

        primeiro = sem_comentarios.split(None, 1)[0].upper()
        if primeiro not in cls._COMANDOS_PERMITIDOS:
            permitidos = ", ".join(cls._COMANDOS_PERMITIDOS)
            raise ConsultaNaoPermitida(
                f"Somente consultas de leitura são permitidas ({permitidos})."
            )

        sem_strings = cls._RE_STRINGS.sub("''", sem_comentarios).upper()
        for palavra in cls._PALAVRAS_BLOQUEADAS:
            if re.search(rf"\b{palavra}\b", sem_strings):
                raise ConsultaNaoPermitida(
                    f"A palavra reservada {palavra} não é permitida no laboratório."
                )

        return re.sub(r";\s*$", "", sql.strip())

    def executar(self, sql: str) -> dict:
        consulta = self.validar(sql)
        inicio = time.perf_counter()
        linhas, truncado = self.fetch_limitado(consulta, limite=self.MAX_LINHAS)
        duracao_ms = (time.perf_counter() - inicio) * 1000
        return {
            "consulta": consulta,
            "linhas": linhas,
            "truncado": truncado,
            "duracao_ms": duracao_ms,
        }

    def explicar(self, sql: str) -> dict:
        consulta = self.validar(sql)
        if consulta.split(None, 1)[0].upper() == "EXPLAIN":
            plano = consulta
        elif consulta.split(None, 1)[0].upper() in ("SELECT", "WITH"):
            plano = f"EXPLAIN {consulta}"
        else:
            raise ConsultaNaoPermitida(
                "O plano de execução está disponível apenas para SELECT/WITH."
            )

        inicio = time.perf_counter()
        linhas, truncado = self.fetch_limitado(plano, limite=200)
        duracao_ms = (time.perf_counter() - inicio) * 1000
        return {
            "consulta": plano,
            "linhas": linhas,
            "truncado": truncado,
            "duracao_ms": duracao_ms,
        }
