import streamlit as st


def dashboard():
    st.title("Visão Geral")
    st.caption("Acompanhe os principais indicadores da operação.")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Faturamento", "R$ 248.500", "+12,4%")

    with col2:
        st.metric("Pedidos", "142", "+8,2%")

    with col3:
        st.metric("Estoque crítico", "12 produtos", "-3")

    with col4:
        st.metric("Entregas em andamento", "27", "+5")
