from core.database import conectar


conexao = conectar()
cursor = conexao.cursor()

try:

    # FORNECEDOR
    cursor.execute("""
        INSERT INTO fornecedores (nome)
        VALUES (%s)
        RETURNING id
    """, ("Tech Distribuidora Ltda",))

    fornecedor_id = cursor.fetchone()[0]

    # CLIENTE
    cursor.execute("""
        INSERT INTO clientes (nome)
        VALUES (%s)
        RETURNING id
    """, ("Comercial Joinville Ltda",))

    cliente_id = cursor.fetchone()[0]

    # PRODUTO
    cursor.execute("""
        SELECT id
        FROM produtos
        WHERE sku = %s
    """, ("NB-PRO14",))

    produto_id = cursor.fetchone()[0]

    # COMPRA
    cursor.execute("""
        INSERT INTO compras (
            numero_compra,
            fornecedor_id,
            previsao_entrega,
            status
        )
        VALUES (%s, %s, %s, %s)
        RETURNING id
    """, (
        "OC-1001",
        fornecedor_id,
        "2026-10-15",
        "APROVADA"
    ))

    compra_id = cursor.fetchone()[0]

    cursor.execute("""
        INSERT INTO itens_compra (
            compra_id,
            produto_id,
            quantidade
        )
        VALUES (%s, %s, %s)
    """, (
        compra_id,
        produto_id,
        50
    ))

    # PEDIDO
    cursor.execute("""
        INSERT INTO pedidos_venda (
            numero_pedido,
            cliente_id,
            status
        )
        VALUES (%s, %s, %s)
        RETURNING id
    """, (
        "PV-5001",
        cliente_id,
        "AGUARDANDO FATURAMENTO"
    ))

    pedido_id = cursor.fetchone()[0]

    cursor.execute("""
        INSERT INTO itens_pedido (
            pedido_id,
            produto_id,
            quantidade
        )
        VALUES (%s, %s, %s)
    """, (
        pedido_id,
        produto_id,
        18
    ))

    conexao.commit()

    print("Dados de teste criados com sucesso!")

except Exception as erro:

    conexao.rollback()

    print("Erro:")
    print(erro)

finally:

    cursor.close()
    conexao.close()
