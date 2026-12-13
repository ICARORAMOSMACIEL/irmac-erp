import streamlit as st
import pandas as pd

from core.database import conectar
from utils.permissions import tem_permissao


# =========================================================
# RESUMO INTEGRADO DO PRODUTO
# =========================================================

def obter_resumo_produto(produto_id):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        # -------------------------------------------------
        # RESERVADO
        # -------------------------------------------------

        cursor.execute(
            """
            SELECT COALESCE(SUM(ip.quantidade), 0)

            FROM itens_pedido ip

            INNER JOIN pedidos_venda pv
                ON pv.id = ip.pedido_id

            WHERE ip.produto_id = %s

            AND pv.status IN (
                'ABERTO',
                'RESERVADO'
            )
            """,
            (produto_id,)
        )

        reservado = cursor.fetchone()[0] or 0


        # -------------------------------------------------
        # AGUARDANDO FATURAMENTO
        # -------------------------------------------------

        cursor.execute(
            """
            SELECT COALESCE(SUM(ip.quantidade), 0)

            FROM itens_pedido ip

            INNER JOIN pedidos_venda pv
                ON pv.id = ip.pedido_id

            WHERE ip.produto_id = %s

            AND pv.status = 'AGUARDANDO FATURAMENTO'
            """,
            (produto_id,)
        )

        aguardando_faturamento = (
            cursor.fetchone()[0] or 0
        )


        # -------------------------------------------------
        # EM SEPARAÇÃO
        # -------------------------------------------------

        cursor.execute(
            """
            SELECT COALESCE(SUM(ip.quantidade), 0)

            FROM itens_pedido ip

            INNER JOIN pedidos_venda pv
                ON pv.id = ip.pedido_id

            WHERE ip.produto_id = %s

            AND pv.status = 'EM SEPARACAO'
            """,
            (produto_id,)
        )

        em_separacao = (
            cursor.fetchone()[0] or 0
        )


        # -------------------------------------------------
        # COMPRA EM ANDAMENTO
        # -------------------------------------------------

        cursor.execute(
            """
            SELECT COALESCE(SUM(ic.quantidade), 0)

            FROM itens_compra ic

            INNER JOIN compras c
                ON c.id = ic.compra_id

            WHERE ic.produto_id = %s

            AND c.status IN (
                'ABERTA',
                'APROVADA',
                'EM TRANSITO'
            )
            """,
            (produto_id,)
        )

        compra_em_andamento = (
            cursor.fetchone()[0] or 0
        )


        return {
            "reservado": reservado,
            "aguardando_faturamento": aguardando_faturamento,
            "em_separacao": em_separacao,
            "compra_em_andamento": compra_em_andamento
        }

    finally:

        cursor.close()
        conexao.close()


# =========================================================
# MOVIMENTAÇÕES DO PRODUTO
# =========================================================

def mostrar_movimentacoes_produto(sku):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.execute(
            """
            SELECT
                m.data_movimentacao,
                m.tipo,
                m.quantidade,
                m.observacao

            FROM movimentacoes_estoque m

            INNER JOIN produtos p
                ON p.id = m.produto_id

            WHERE p.sku = %s

            ORDER BY m.data_movimentacao DESC
            """,
            (sku,)
        )

        registros = cursor.fetchall()

    finally:

        cursor.close()
        conexao.close()


    if not registros:

        st.info(
            "Esse produto ainda não possui movimentações."
        )

        return


    df_mov = pd.DataFrame(
        registros,
        columns=[
            "Data",
            "Tipo",
            "Quantidade",
            "Observação"
        ]
    )

    st.dataframe(
        df_mov,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# COMPRAS DO PRODUTO
# =========================================================

def mostrar_compras_produto(sku):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.execute(
            """
            SELECT
                c.numero_compra,
                f.nome,
                ic.quantidade,
                c.status,
                c.previsao_entrega

            FROM itens_compra ic

            INNER JOIN compras c
                ON c.id = ic.compra_id

            INNER JOIN fornecedores f
                ON f.id = c.fornecedor_id

            INNER JOIN produtos p
                ON p.id = ic.produto_id

            WHERE p.sku = %s

            ORDER BY c.data_compra DESC
            """,
            (sku,)
        )

        registros = cursor.fetchall()

    finally:

        cursor.close()
        conexao.close()


    if not registros:

        st.info(
            "Nenhuma compra encontrada para este produto."
        )

        return


    df_compras = pd.DataFrame(
        registros,
        columns=[
            "Compra",
            "Fornecedor",
            "Quantidade",
            "Status",
            "Previsão de entrega"
        ]
    )

    st.dataframe(
        df_compras,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# PEDIDOS DO PRODUTO
# =========================================================

def mostrar_pedidos_produto(sku):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.execute(
            """
            SELECT
                pv.numero_pedido,
                c.nome,
                ip.quantidade,
                pv.status,
                pv.data_pedido

            FROM itens_pedido ip

            INNER JOIN pedidos_venda pv
                ON pv.id = ip.pedido_id

            INNER JOIN clientes c
                ON c.id = pv.cliente_id

            INNER JOIN produtos p
                ON p.id = ip.produto_id

            WHERE p.sku = %s

            ORDER BY pv.data_pedido DESC
            """,
            (sku,)
        )

        registros = cursor.fetchall()

    finally:

        cursor.close()
        conexao.close()


    if not registros:

        st.info(
            "Nenhum pedido encontrado para este produto."
        )

        return


    df_pedidos = pd.DataFrame(
        registros,
        columns=[
            "Pedido",
            "Cliente",
            "Quantidade",
            "Status",
            "Data"
        ]
    )

    st.dataframe(
        df_pedidos,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# CONSULTA DE PRODUTO
# =========================================================

def consultar_produto():

    st.subheader(
        "Consulta de produto"
    )


    # -----------------------------------------------------
    # FILTROS
    # -----------------------------------------------------

    col1, col2, col3 = st.columns(3)


    with col1:

        pesquisa_sku = st.text_input(
            "SKU",
            placeholder="Ex.: NB-PRO14",
            key="estoque_pesquisa_sku"
        )


    with col2:

        pesquisa_descricao = st.text_input(
            "Descrição",
            placeholder="Ex.: Notebook",
            key="estoque_pesquisa_descricao"
        )


    with col3:

        pesquisa_codigo_barras = st.text_input(
            "Código de barras",
            placeholder="Ex.: 7891000000011",
            key="estoque_pesquisa_codigo_barras"
        )


    # -----------------------------------------------------
    # SEM PESQUISA
    # -----------------------------------------------------

    if (
        not pesquisa_sku
        and not pesquisa_descricao
        and not pesquisa_codigo_barras
    ):

        st.info(
            "Informe SKU, descrição ou código de barras."
        )

        return


    # -----------------------------------------------------
    # MONTA CONSULTA
    # -----------------------------------------------------

    filtros = []
    parametros = []


    if pesquisa_sku:

        filtros.append(
            "sku ILIKE %s"
        )

        parametros.append(
            f"%{pesquisa_sku}%"
        )


    if pesquisa_descricao:

        filtros.append(
            "descricao ILIKE %s"
        )

        parametros.append(
            f"%{pesquisa_descricao}%"
        )


    if pesquisa_codigo_barras:

        filtros.append(
            "codigo_barras ILIKE %s"
        )

        parametros.append(
            f"%{pesquisa_codigo_barras}%"
        )


    consulta = f"""
        SELECT
            id,
            sku,
            codigo_barras,
            descricao,
            categoria,
            estoque_atual,
            estoque_minimo,
            localizacao,
            status

        FROM produtos

        WHERE {" AND ".join(filtros)}

        ORDER BY descricao

        LIMIT 50
    """


    conexao = conectar()
    cursor = conexao.cursor()


    try:

        cursor.execute(
            consulta,
            parametros
        )

        produtos = cursor.fetchall()

    finally:

        cursor.close()
        conexao.close()


    # -----------------------------------------------------
    # SEM RESULTADO
    # -----------------------------------------------------

    if not produtos:

        st.warning(
            "Nenhum produto encontrado."
        )

        return


    # -----------------------------------------------------
    # MONTA TABELA
    # -----------------------------------------------------

    dados = []


    for produto in produtos:

        produto_id = produto[0]
        sku = produto[1]
        codigo_barras = produto[2]
        descricao = produto[3]
        categoria = produto[4]

        estoque_atual = (
            produto[5] or 0
        )

        estoque_minimo = (
            produto[6] or 0
        )

        localizacao = produto[7]


        # -------------------------------------------------
        # RESUMO
        # -------------------------------------------------

        resumo = obter_resumo_produto(
            produto_id
        )


        reservado = (
            resumo["reservado"]
        )

        aguardando_faturamento = (
            resumo["aguardando_faturamento"]
        )

        em_separacao = (
            resumo["em_separacao"]
        )

        compra_em_andamento = (
            resumo["compra_em_andamento"]
        )


        # -------------------------------------------------
        # DISPONÍVEL
        # -------------------------------------------------

        disponivel = (
            estoque_atual
            - reservado
            - aguardando_faturamento
            - em_separacao
        )


        # -------------------------------------------------
        # PROJETADO
        # -------------------------------------------------

        estoque_projetado = (
            disponivel
            + compra_em_andamento
        )


        # -------------------------------------------------
        # STATUS
        # -------------------------------------------------

        if disponivel <= 0:

            status_estoque = "CRÍTICO"

        elif disponivel <= estoque_minimo:

            status_estoque = "BAIXO"

        else:

            status_estoque = "NORMAL"


        dados.append(
            {
                "SKU": sku,
                "Código de barras": codigo_barras,
                "Produto": descricao,
                "Categoria": categoria,
                "Estoque": estoque_atual,
                "Reservado": reservado,
                "Ag. faturamento": aguardando_faturamento,
                "Separação": em_separacao,
                "Disponível": disponivel,
                "Compra aberta": compra_em_andamento,
                "Projetado": estoque_projetado,
                "Mínimo": estoque_minimo,
                "Localização": localizacao,
                "Status": status_estoque
            }
        )


    df = pd.DataFrame(
        dados
    )


    st.caption(
        "Clique em uma linha para visualizar os detalhes do produto."
    )


    evento = st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        on_select="rerun",
        selection_mode="single-row",
        key="tabela_consulta_estoque"
    )


    # =====================================================
    # PRODUTO SELECIONADO
    # =====================================================

    if evento.selection.rows:

        indice = (
            evento.selection.rows[0]
        )


        produto_selecionado = (
            df.iloc[indice]
        )


        sku_selecionado = (
            produto_selecionado["SKU"]
        )


        descricao_selecionada = (
            produto_selecionado["Produto"]
        )


        codigo_barras_selecionado = (
            produto_selecionado[
                "Código de barras"
            ]
        )


        st.divider()


        st.subheader(
            descricao_selecionada
        )


        col1, col2 = st.columns(2)


        with col1:

            st.write(
                f"**SKU:** {sku_selecionado}"
            )


        with col2:

            st.write(
                f"**Código de barras:** "
                f"{codigo_barras_selecionado or '-'}"
            )


        # -------------------------------------------------
        # ABAS
        # -------------------------------------------------

        aba1, aba2, aba3 = st.tabs(
            [
                "📦 Movimentações",
                "🛒 Compras",
                "📋 Pedidos"
            ]
        )


        with aba1:

            mostrar_movimentacoes_produto(
                sku_selecionado
            )


        with aba2:

            mostrar_compras_produto(
                sku_selecionado
            )


        with aba3:

            mostrar_pedidos_produto(
                sku_selecionado
            )


# =========================================================
# CADASTRAR PRODUTO
# =========================================================

def cadastrar_produto():

    st.subheader(
        "Cadastrar produto"
    )


    with st.form(
        "form_produto"
    ):

        col1, col2 = st.columns(2)


        with col1:

            sku = st.text_input(
                "SKU *",
                key="cadastro_produto_sku"
            )


            codigo_barras = st.text_input(
                "Código de barras",
                key="cadastro_produto_codigo_barras"
            )


            descricao = st.text_input(
                "Descrição *",
                key="cadastro_produto_descricao"
            )


            categoria = st.text_input(
                "Categoria",
                key="cadastro_produto_categoria"
            )


        with col2:

            estoque_inicial = st.number_input(
                "Estoque inicial",
                min_value=0,
                step=1,
                key="cadastro_produto_estoque"
            )


            estoque_minimo = st.number_input(
                "Estoque mínimo",
                min_value=0,
                step=1,
                key="cadastro_produto_minimo"
            )


            localizacao = st.text_input(
                "Localização",
                placeholder="Ex.: A1-01",
                key="cadastro_produto_localizacao"
            )


        salvar = st.form_submit_button(
            "Salvar produto",
            type="primary"
        )


    if salvar:

        if not sku or not descricao:

            st.warning(
                "SKU e descrição são obrigatórios."
            )

            return


        conexao = conectar()
        cursor = conexao.cursor()


        try:

            cursor.execute(
                """
                INSERT INTO produtos (
                    sku,
                    codigo_barras,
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
                    %s,
                    %s
                )
                """,
                (
                    sku.strip().upper(),

                    codigo_barras.strip()
                    if codigo_barras
                    else None,

                    descricao.strip(),

                    categoria.strip()
                    if categoria
                    else None,

                    estoque_inicial,

                    estoque_minimo,

                    localizacao.strip().upper()
                    if localizacao
                    else None,

                    "Ativo"
                )
            )


            conexao.commit()


            st.success(
                "Produto cadastrado com sucesso."
            )


        except Exception as erro:

            conexao.rollback()

            st.error(
                f"Erro ao cadastrar produto: {erro}"
            )


        finally:

            cursor.close()
            conexao.close()


# =========================================================
# ENTRADA DE ESTOQUE
# =========================================================

def entrada_estoque():

    st.subheader(
        "Entrada de estoque"
    )

    st.info(
        "Aqui será registrada a entrada de produtos."
    )


# =========================================================
# SAÍDA DE ESTOQUE
# =========================================================

def saida_estoque():

    st.subheader(
        "Saída de estoque"
    )

    st.info(
        "Aqui será registrada a saída de produtos."
    )


# =========================================================
# INVENTÁRIO
# =========================================================

def inventario():

    st.subheader(
        "Inventário"
    )

    st.info(
        "Aqui será realizado o inventário físico."
    )


# =========================================================
# AJUSTE DE ESTOQUE
# =========================================================

def ajuste_estoque():

    st.subheader(
        "Ajuste de estoque"
    )

    st.info(
        "Aqui serão realizados ajustes manuais."
    )


# =========================================================
# TODAS AS MOVIMENTAÇÕES
# =========================================================

def movimentacoes():

    st.subheader(
        "Movimentações de estoque"
    )


    conexao = conectar()
    cursor = conexao.cursor()


    try:

        cursor.execute(
            """
            SELECT
                m.id,
                p.sku,
                p.descricao,
                m.tipo,
                m.quantidade,
                m.data_movimentacao,
                m.observacao

            FROM movimentacoes_estoque m

            INNER JOIN produtos p
                ON p.id = m.produto_id

            ORDER BY
                m.data_movimentacao DESC

            LIMIT 100
            """
        )


        registros = (
            cursor.fetchall()
        )


    finally:

        cursor.close()
        conexao.close()


    if not registros:

        st.info(
            "Ainda não existem movimentações."
        )

        return


    df = pd.DataFrame(
        registros,
        columns=[
            "ID",
            "SKU",
            "Produto",
            "Tipo",
            "Quantidade",
            "Data",
            "Observação"
        ]
    )


    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# MÓDULO PRINCIPAL DE ESTOQUE
# =========================================================

def estoque():

    usuario = (
        st.session_state.usuario
    )

    perfil = (
        usuario["perfil"]
    )


    # =====================================================
    # CABEÇALHO
    # =====================================================

    st.title(
        "Estoque"
    )

    st.caption(
        "Controle e disponibilidade de produtos"
    )


    # =====================================================
    # MENU HORIZONTAL
    # =====================================================

    opcoes = [
        "Consultar"
    ]


    if tem_permissao(
        perfil,
        "estoque",
        "criar"
    ):

        opcoes.append(
            "Cadastrar"
        )


    if tem_permissao(
        perfil,
        "estoque",
        "entrada"
    ):

        opcoes.append(
            "Entrada"
        )


    if tem_permissao(
        perfil,
        "estoque",
        "saida"
    ):

        opcoes.append(
            "Saída"
        )


    if tem_permissao(
        perfil,
        "estoque",
        "inventario"
    ):

        opcoes.append(
            "Inventário"
        )


    if tem_permissao(
        perfil,
        "estoque",
        "ajustar"
    ):

        opcoes.append(
            "Ajuste"
        )


    if tem_permissao(
        perfil,
        "estoque",
        "visualizar"
    ):

        opcoes.append(
            "Movimentações"
        )


    acao = st.radio(
        "Menu estoque",
        opcoes,
        horizontal=True,
        label_visibility="collapsed",
        key="menu_horizontal_estoque"
    )


    st.divider()


    # =====================================================
    # ROTAS
    # =====================================================

    if acao == "Consultar":

        consultar_produto()


    elif acao == "Cadastrar":

        cadastrar_produto()


    elif acao == "Entrada":

        entrada_estoque()


    elif acao == "Saída":

        saida_estoque()


    elif acao == "Inventário":

        inventario()


    elif acao == "Ajuste":

        ajuste_estoque()


    elif acao == "Movimentações":

        movimentacoes()