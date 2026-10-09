PERMISSOES_POR_PERFIL = {
    "Administrador": [
        "Visão Geral",
        "Estoque",
        "Vendas",
        "Compras",
        "Expedição",
        "Financeiro",
        "Perfis e Permissões",
        "Relatórios",
    ],

    "Gerente Logístico": [
        "Visão Geral",
        "Estoque",
        "Compras",
        "Expedição",
        "Relatórios",
    ],

    "Financeiro": [
        "Visão Geral",
        "Financeiro",
        "Relatórios",
    ],

    "Comercial": [
        "Visão Geral",
        "Vendas",
        "Relatórios",
    ],

    "Operador": [
        "Visão Geral",
        "Estoque",
        "Expedição",
    ],
}


ACOES_POR_PERFIL = {
    "Administrador": {
    "estoque": [
        "visualizar",
        "criar",
        "entrada",
        "saida",
        "inventario",
        "ajustar",
        "editar",
        "excluir"
    ],

        "compras": [
            "visualizar",
            "criar",
            "editar",
            "aprovar"
        ],

        "financeiro": [
            "visualizar",
            "criar",
            "editar",
            "excluir"
        ]
    },

    "Gerente Logístico": {
        "estoque": [
            "visualizar",
            "criar",
            "editar",
            "ajustar"
        ],

        "compras": [
            "visualizar",
            "criar",
            "aprovar"
        ]
    },

    "Operador": {
        "estoque": [
            "visualizar"
        ]
    }
}


def paginas_permitidas(perfil):
    return PERMISSOES_POR_PERFIL.get(perfil, [])

def tem_permissao(perfil, modulo, acao):
    permissoes = ACOES_POR_PERFIL.get(perfil, {})
    acoes = permissoes.get(modulo, [])

    return acao in acoes