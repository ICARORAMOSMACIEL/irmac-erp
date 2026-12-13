import os

import psycopg


def _config_value(name, default=None):
    """Lê a configuração de variável de ambiente ou dos secrets do Streamlit."""
    value = os.environ.get(name)
    if value:
        return value
    try:
        import streamlit as st

        return st.secrets.get(name, default)
    except Exception:
        return default


DB_CONFIG = {
    "host": _config_value("DB_HOST", "localhost"),
    "port": int(_config_value("DB_PORT", "5432")),
    "dbname": _config_value("DB_NAME", "irmac_erp"),
    "user": _config_value("DB_USER", "postgres"),
    "password": _config_value("DB_PASSWORD"),
}


def conectar():
    if not DB_CONFIG["password"]:
        raise RuntimeError(
            "Defina DB_PASSWORD no ambiente ou nos secrets do Streamlit."
        )
    return psycopg.connect(**DB_CONFIG)


def criar_tabelas():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fornecedores (
        id SERIAL PRIMARY KEY,
        nome VARCHAR(200) NOT NULL,
        status VARCHAR(30) DEFAULT 'Ativo'
    )
""")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS compras (
            id SERIAL PRIMARY KEY,
            numero_compra VARCHAR(50) UNIQUE NOT NULL,
            fornecedor_id INTEGER NOT NULL,
            data_compra DATE DEFAULT CURRENT_DATE,
            previsao_entrega DATE,
            status VARCHAR(50) DEFAULT 'ABERTA',

            FOREIGN KEY (fornecedor_id)
            REFERENCES fornecedores(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS itens_compra (
            id SERIAL PRIMARY KEY,
            compra_id INTEGER NOT NULL,
            produto_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,

            FOREIGN KEY (compra_id)
            REFERENCES compras(id),

            FOREIGN KEY (produto_id)
            REFERENCES produtos(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(200) NOT NULL,
            status VARCHAR(30) DEFAULT 'Ativo'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos_venda (
            id SERIAL PRIMARY KEY,
            numero_pedido VARCHAR(50) UNIQUE NOT NULL,
            cliente_id INTEGER NOT NULL,
            data_pedido DATE DEFAULT CURRENT_DATE,
            status VARCHAR(50) DEFAULT 'ABERTO',

            FOREIGN KEY (cliente_id)
            REFERENCES clientes(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS itens_pedido (
            id SERIAL PRIMARY KEY,
            pedido_id INTEGER NOT NULL,
            produto_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,

            FOREIGN KEY (pedido_id)
            REFERENCES pedidos_venda(id),

            FOREIGN KEY (produto_id)
            REFERENCES produtos(id)
        )
    """)
    
    
    
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(150) NOT NULL,
            email VARCHAR(150) UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            perfil VARCHAR(100) NOT NULL,
            status VARCHAR(30) DEFAULT 'Ativo'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id SERIAL PRIMARY KEY,
            sku VARCHAR(100) UNIQUE NOT NULL,
            descricao VARCHAR(255) NOT NULL,
            categoria VARCHAR(150),
            estoque_atual INTEGER DEFAULT 0,
            estoque_minimo INTEGER DEFAULT 0,
            localizacao VARCHAR(100),
            status VARCHAR(30) DEFAULT 'Ativo'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movimentacoes_estoque (
            id SERIAL PRIMARY KEY,

            produto_id INTEGER NOT NULL,

            tipo VARCHAR(50) NOT NULL,

            quantidade INTEGER NOT NULL,

            data_movimentacao TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,

            usuario_id INTEGER,

            observacao TEXT,

            CONSTRAINT fk_produto
                FOREIGN KEY (produto_id)
                REFERENCES produtos(id),

            CONSTRAINT fk_usuario
                FOREIGN KEY (usuario_id)
                REFERENCES usuarios(id)
        )
    """)

    conexao.commit()

    cursor.close()
    conexao.close()