import os
from pathlib import Path
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Carrega o arquivo .env localizado na raiz do projeto
ROOT_DIR = Path(__file__).resolve().parents[2]
load_dotenv(ROOT_DIR / ".env")


def get_connection():
    """Abre e retorna uma conexão ativa com o banco MySQL."""
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "campeonato"),
            charset="utf8mb4",
            use_unicode=True,
        )
        return connection
    except Error as e:
        raise ConnectionError(f"Erro ao conectar ao MySQL: {e}") from e