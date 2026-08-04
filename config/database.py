import psycopg2
from psycopg2 import Error

# Configurações do banco de dados
DB_CONFIG = {
    "host": "localhost",
    "database": "clientes_db",
    "user": "postgres",
    "password": "sua_senha",
    "port": "5432"
}

def get_connection():
    """Retorna uma conexão ativa com o banco de dados PostgreSQL."""
    try:
        connection = psycopg2.connect(**DB_CONFIG)
        return connection
    except Error as e:
        raise Exception(f"Erro ao conectar ao banco de dados: {e}")
