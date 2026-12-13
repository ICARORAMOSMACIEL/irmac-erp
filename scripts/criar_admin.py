from core.database import conectar, criar_tabelas


criar_tabelas()

conexao = conectar()
cursor = conexao.cursor()

try:
    cursor.execute(
        """
        INSERT INTO usuarios (
            nome,
            email,
            senha,
            perfil,
            status
        )
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            "Administrador",
            "icaro@icaroo.com",
            "menino",
            "Administrador",
            "Ativo"
        )
    )

    conexao.commit()

    print("Administrador criado com sucesso!")

except Exception as erro:
    conexao.rollback()
    print("Erro ao criar administrador:")
    print(erro)

finally:
    cursor.close()
    conexao.close()