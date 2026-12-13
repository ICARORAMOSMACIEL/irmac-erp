from core.database import conectar

conexao = conectar()
cursor = conexao.cursor()

cursor.execute("""
    SELECT id, nome, email, senha, perfil, status
    FROM usuarios
""")

usuarios = cursor.fetchall()

conexao.close()

print("Usuários encontrados:")

for usuario in usuarios:
    print(usuario)
