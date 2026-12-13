import streamlit as st

from core.database import criar_tabelas
from core.auth import autenticar

from modules.dashboard import dashboard
from modules.estoque import estoque
from modules.vendas import vendas
from modules.compras import compras
from modules.expedicao import expedicao
from modules.financeiro import financeiro
from modules.permissoes import permissoes
from modules.relatorios import relatorios
from utils.permissions import paginas_permitidas
from utils.styles import aplicar_estilo
# from utils.topbar import render_topbar


st.set_page_config(
    page_title="IRMAC ERP",
    page_icon="🧩",
    layout="wide"
)

criar_tabelas()


# Inicializa a sessão
if "usuario" not in st.session_state:
    st.session_state.usuario = None


def tela_login():

    st.title("IRMAC ERP")
    st.caption("Gestão e Inteligência Operacional")

    st.subheader("Entrar no sistema")

    with st.form("form_login"):

        email = st.text_input(
            "E-mail",
            placeholder="admin@irmac.com"
        )

        senha = st.text_input(
            "Senha",
            type="password"
        )

        entrar = st.form_submit_button(
            "Entrar",
            type="primary"
        )

    if entrar:

        email = email.strip().lower()

        usuario = autenticar(
            email,
            senha
        )

        if usuario:

            if usuario[4] != "Ativo":
                st.error("Usuário inativo.")
                return

            st.session_state.usuario = {
                "id": usuario[0],
                "nome": usuario[1],
                "email": usuario[2],
                "perfil": usuario[3],
                "status": usuario[4]
            }

            st.rerun()

        else:
            st.error("E-mail ou senha inválidos.")


def menu_superior(usuario, pagina):

    placeholders = {
        "Visão Geral": "Buscar clientes, pedidos, produtos...",
        "Estoque": "Buscar produtos, SKU, categorias...",
        "Vendas": "Buscar pedidos, clientes, vendedores...",
        "Compras": "Buscar pedidos, fornecedores...",
        "Expedição": "Buscar pedidos, cargas, transportadoras...",
        "Financeiro": "Buscar contas, lançamentos...",
        "Perfis e Permissões": "Buscar usuários, perfis...",
        "Relatórios": "Buscar relatórios..."
    }

    placeholder = placeholders.get(
        pagina,
        "Buscar no sistema..."
    )

    col1, col2, col3 = st.columns([2, 5, 2])

    with col1:
        st.markdown(f"### {pagina}")

    with col2:
        st.text_input(
            "Buscar",
            placeholder=placeholder,
            label_visibility="collapsed",
            key=f"busca_{pagina}"
        )

    with col3:
        st.markdown(
            f"👤 **{usuario['nome']}**  \n"
            f"{usuario['perfil']}"
        )

    st.divider()



def sistema():

    usuario = st.session_state.usuario

    menu_superior(usuario)

    # Sidebar
    st.sidebar.title("IRMAC ERP")
    st.sidebar.caption("Gestão e Inteligência Operacional")

    st.sidebar.divider()

    st.sidebar.write(
        f"👤 **{usuario['nome']}**"
    )

    st.sidebar.caption(
        usuario["perfil"]
    )

    st.sidebar.divider()

def sistema():

    usuario = st.session_state.usuario

    # Sidebar
    st.sidebar.title("IRMAC ERP")
    st.sidebar.caption("Gestão e Inteligência Operacional")

    st.sidebar.divider()

    st.sidebar.write(
        f"👤 **{usuario['nome']}**"
    )

    st.sidebar.caption(
        usuario["perfil"]
    )

    st.sidebar.divider()

    perfil = usuario["perfil"]

    paginas = paginas_permitidas(perfil)

    pagina = st.sidebar.radio(
        "Navegação",
        paginas
)

    # Agora o menu superior sabe qual página está ativa
    menu_superior(usuario, pagina)

    st.sidebar.divider()

    if st.sidebar.button("Sair"):

        for chave in list(st.session_state.keys()):
            del st.session_state[chave]

        st.rerun()

    if pagina == "Visão Geral":
        dashboard()

    elif pagina == "Estoque":
        estoque()

    elif pagina == "Vendas":
        vendas()

    elif pagina == "Compras":
        compras()

    elif pagina == "Expedição":
        expedicao()

    elif pagina == "Financeiro":
        financeiro()

    elif pagina == "Perfis e Permissões":
        permissoes()

    elif pagina == "Relatórios":
        relatorios()


# Controle principal
if st.session_state.usuario is None:
    tela_login()

else:
    sistema()