from mysql.connector import Error
from src.config.db_connection import get_connection


class BaseRepository:
    @staticmethod
    def _tratar_erro_mysql(erro: Error) -> ValueError:
        """Converte códigos técnicos do MySQL em mensagens amigáveis para a interface."""
        if erro.errno == 1451:
            return ValueError(
                "Não é possível excluir este registro pois ele está vinculado a outros dados (integridade referencial)."
            )
        if erro.errno == 1452:
            return ValueError(
                "Registro relacionado não encontrado. Verifique os IDs selecionados."
            )
        if erro.errno == 3819:
            return ValueError(
                f"Regra de validação do banco violada (CHECK): {erro.msg}"
            )
        return ValueError(f"Erro no banco de dados ({erro.errno}): {erro.msg}")

    def fetch_all(self, query: str, params: tuple = ()) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(query, params)
            return cursor.fetchall()
        except Error as e:
            raise self._tratar_erro_mysql(e) from e
        finally:
            cursor.close()
            conn.close()

    def fetch_limitado(
        self, query: str, params: tuple = (), limite: int = 500
    ) -> tuple[list[dict], bool]:
        """Executa um SELECT e devolve (linhas, houve_truncamento).

        Busca ``limite + 1`` linhas para saber se o resultado foi cortado, sem
        carregar tabelas inteiras na memória.
        """
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(query, params)
            linhas = cursor.fetchmany(limite + 1)
            truncado = len(linhas) > limite
            return linhas[:limite], truncado
        except Error as e:
            raise self._tratar_erro_mysql(e) from e
        finally:
            cursor.close()
            conn.close()

    def fetch_one(self, query: str, params: tuple = ()) -> dict | None:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(query, params)
            return cursor.fetchone()
        except Error as e:
            raise self._tratar_erro_mysql(e) from e
        finally:
            cursor.close()
            conn.close()

    def execute_write(self, query: str, params: tuple = ()) -> int:
        """Executa INSERT, UPDATE ou DELETE e retorna lastrowid ou rowcount."""
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(query, params)
            conn.commit()
            return cursor.lastrowid if cursor.lastrowid else cursor.rowcount
        except Error as e:
            conn.rollback()
            raise self._tratar_erro_mysql(e) from e
        finally:
            cursor.close()
            conn.close()

    def call_procedure(self, proc_name: str, args: list) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.callproc(proc_name, args)
            conn.commit()
        except Error as e:
            conn.rollback()
            raise self._tratar_erro_mysql(e) from e
        finally:
            cursor.close()
            conn.close()