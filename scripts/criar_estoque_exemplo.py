from core.database import conectar


produtos = [
    (
        "NB-PRO14",
        "Notebook Pro 14",
        "Informática",
        128,
        40,
        "A1-01",
        "Ativo"
    ),
    (
        "MON-24",
        "Monitor 24 Polegadas",
        "Informática",
        43,
        25,
        "A1-02",
        "Ativo"
    ),
    (
        "TEC-MEC01",
        "Teclado Mecânico RGB",
        "Periféricos",
        87,
        20,
        "A2-01",
        "Ativo"
    ),
    (
        "MOU-WL01",
        "Mouse Wireless",
        "Periféricos",
        15,
        20,
        "A2-02",
        "Ativo"
    ),
    (
        "CAB-HDMI2",
        "Cabo HDMI 2 Metros",
        "Acessórios",
        220,
        50,
        "A3-01",
        "Ativo"
    ),
    (
        "HUB-USBC",
        "Hub USB-C 6 Portas",
        "Acessórios",
        8,
        15,
        "A3-02",
        "Ativo"
    ),
    (
        "SSD-1TB",
        "SSD NVMe 1TB",
        "Armazenamento",
        62,
        20,
        "B1-01",
        "Ativo"
    ),
    (
        "MEM-16GB",
        "Memória RAM 16GB DDR4",
        "Componentes",
        95,
        30,
        "B1-02",
        "Ativo"
    ),
    (
        "IMP-LASER",
        "Impressora Laser",
        "Impressoras",
        12,
        10,
        "B2-01",
        "Ativo"
    ),
    (
        "HEAD-BT01",
        "Headset Bluetooth",
        "Áudio",
        0,
        15,
        "B2-02",
        "Ativo"
    )
]


conexao = conectar()
cursor = conexao.cursor()

try:

    for produto in produtos:

        cursor.execute(
            """
            INSERT INTO produtos (
                sku,
                descricao,
                categoria,
                estoque_atual,
                estoque_minimo,
                localizacao,
                status
            )
            VALUES (
                %s,
                %s,
                %s,
                %s,
                %s,
                %s,
                %s
            )
            ON CONFLICT (sku) DO NOTHING
            """,
            produto
        )

    conexao.commit()

    print("Estoque de exemplo criado com sucesso!")

except Exception as erro:

    conexao.rollback()

    print("Erro ao criar estoque:")
    print(erro)

finally:

    cursor.close()
    conexao.close()