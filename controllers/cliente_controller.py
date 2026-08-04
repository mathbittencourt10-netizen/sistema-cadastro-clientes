from psycopg2 import Error
from typing import List
from config.database import get_connection
from models.cliente import Cliente


class ClienteController:
    """Responsável por todas as operações de banco de dados para clientes."""

    def __init__(self):
        self._criar_tabela()

    def _criar_tabela(self):
        """Cria a tabela de clientes caso não exista."""
        sql = """
            CREATE TABLE IF NOT EXISTS clientes (
                id        SERIAL PRIMARY KEY,
                nome      VARCHAR(100) NOT NULL,
                email     VARCHAR(100) NOT NULL UNIQUE,
                telefone  VARCHAR(20),
                cpf       VARCHAR(14)  NOT NULL UNIQUE,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql)
            conn.commit()
        finally:
            conn.close()

    def cadastrar(self, cliente: Cliente) -> int:
        """Insere um novo cliente e retorna o ID gerado."""
        sql = """
            INSERT INTO clientes (nome, email, telefone, cpf)
            VALUES (%s, %s, %s, %s) RETURNING id;
        """
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql, (cliente.nome, cliente.email, cliente.telefone, cliente.cpf))
                cliente_id = cursor.fetchone()[0]
            conn.commit()
            return cliente_id
        except Error as e:
            conn.rollback()
            raise Exception(f"Erro ao cadastrar cliente: {e}")
        finally:
            conn.close()

    def listar(self) -> List[Cliente]:
        """Retorna todos os clientes ordenados por nome."""
        sql = "SELECT id, nome, email, telefone, cpf FROM clientes ORDER BY nome;"
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql)
                return [
                    Cliente(id=r[0], nome=r[1], email=r[2], telefone=r[3], cpf=r[4])
                    for r in cursor.fetchall()
                ]
        finally:
            conn.close()

    def buscar_por_nome(self, nome: str) -> List[Cliente]:
        """Busca clientes cujo nome contenha o texto informado (case-insensitive)."""
        sql = """
            SELECT id, nome, email, telefone, cpf
            FROM clientes WHERE nome ILIKE %s ORDER BY nome;
        """
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql, (f"%{nome}%",))
                return [
                    Cliente(id=r[0], nome=r[1], email=r[2], telefone=r[3], cpf=r[4])
                    for r in cursor.fetchall()
                ]
        finally:
            conn.close()

    def atualizar(self, cliente: Cliente) -> None:
        """Atualiza os dados de um cliente existente."""
        sql = """
            UPDATE clientes
            SET nome = %s, email = %s, telefone = %s, cpf = %s
            WHERE id = %s;
        """
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql, (cliente.nome, cliente.email, cliente.telefone, cliente.cpf, cliente.id))
            conn.commit()
        except Error as e:
            conn.rollback()
            raise Exception(f"Erro ao atualizar cliente: {e}")
        finally:
            conn.close()

    def excluir(self, cliente_id: int) -> None:
        """Remove um cliente pelo ID."""
        sql = "DELETE FROM clientes WHERE id = %s;"
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql, (cliente_id,))
            conn.commit()
        except Error as e:
            conn.rollback()
            raise Exception(f"Erro ao excluir cliente: {e}")
        finally:
            conn.close()
