from core.database import conectar


def autenticar(email, senha):

    email = email.strip().lower()

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT
            id,
            nome,
            email,
            perfil,
            status
        FROM usuarios
        WHERE LOWER(email) = %s
        AND senha = %s
        """,
        (
            email,
            senha
        )
    )

    usuario = cursor.fetchone()

    cursor.close()
    conexao.close()

    return usuario