import streamlit as st


def aplicar_estilo():

    st.markdown(
        """
        <style>

        /* ===============================
           CORES GERAIS
        =============================== */

        :root {
            --bg-main: #F8FAFC;
            --bg-card: #FFFFFF;
            --bg-sidebar: #0F172A;

            --primary: #2563EB;
            --primary-hover: #1D4ED8;
            --primary-soft: #EFF6FF;

            --text-main: #0F172A;
            --text-secondary: #64748B;

            --border: #E2E8F0;

            --success: #16A34A;
            --warning: #D97706;
            --danger: #DC2626;
        }


        /* ===============================
           APP
        =============================== */

        .stApp {
            background: var(--bg-main);
            color: var(--text-main);
        }


        /* ===============================
           CONTAINER PRINCIPAL
        =============================== */

        .block-container {
            max-width: 1500px;
            padding-top: 2rem;
            padding-bottom: 4rem;
            padding-left: 2rem;
            padding-right: 2rem;
        }


        /* ===============================
           SIDEBAR
        =============================== */

        [data-testid="stSidebar"] {
            background:
                linear-gradient(
                    180deg,
                    #0F172A 0%,
                    #111827 100%
                );

            border-right: 1px solid #1E293B;
        }

        [data-testid="stSidebar"] * {
            color: #F8FAFC;
        }


        /* título sidebar */

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: #FFFFFF;
        }


        /* ===============================
           TÍTULOS
        =============================== */

        h1 {
            color: var(--text-main);
            font-size: 2rem !important;
            font-weight: 700 !important;
            letter-spacing: -0.04em;
        }

        h2 {
            color: var(--text-main);
            font-weight: 650 !important;
            letter-spacing: -0.02em;
        }

        h3 {
            color: var(--text-main);
            font-weight: 600 !important;
        }

        p {
            color: var(--text-secondary);
        }


        /* ===============================
           INPUTS
        =============================== */

        .stTextInput input {
            background-color: #FFFFFF;
            color: var(--text-main);

            border: 1px solid var(--border);
            border-radius: 10px;

            min-height: 44px;

            padding-left: 14px;

            transition: all 0.2s ease;
        }


        .stTextInput input:hover {
            border-color: #CBD5E1;
        }


        .stTextInput input:focus {
            border-color: var(--primary);

            box-shadow:
                0 0 0 3px
                rgba(37, 99, 235, 0.12);
        }


        /* ===============================
           SELECTBOX
        =============================== */

        [data-baseweb="select"] > div {
            background-color: #FFFFFF;

            color: var(--text-main);

            border-color: var(--border);

            border-radius: 10px;

            min-height: 44px;
        }


        /* ===============================
           BOTÕES
        =============================== */

        .stButton > button {

            background:
                linear-gradient(
                    135deg,
                    #2563EB,
                    #1D4ED8
                );

            color: #FFFFFF;

            border: none;

            border-radius: 10px;

            min-height: 42px;

            padding:
                0.55rem
                1.15rem;

            font-weight: 600;

            box-shadow:
                0 2px 6px
                rgba(37, 99, 235, 0.20);

            transition:
                all
                0.18s
                ease;
        }


        .stButton > button:hover {

            background:
                linear-gradient(
                    135deg,
                    #1D4ED8,
                    #1E40AF
                );

            transform:
                translateY(-1px);

            box-shadow:
                0 5px 12px
                rgba(37, 99, 235, 0.24);

            color: #FFFFFF;
        }


        /* ===============================
           TABELAS
        =============================== */

        [data-testid="stDataFrame"] {

            background: #FFFFFF;

            border:
                1px solid
                var(--border);

            border-radius: 14px;

            overflow: hidden;

            box-shadow:
                0 1px 3px
                rgba(15, 23, 42, 0.04),
                0 4px 12px
                rgba(15, 23, 42, 0.03);
        }


        /* ===============================
           TABS
        =============================== */

        .stTabs [data-baseweb="tab-list"] {

            gap: 6px;

            background: transparent;

            border-bottom:
                1px solid
                var(--border);
        }


        .stTabs [data-baseweb="tab"] {

            height: 44px;

            background: transparent;

            border-radius:
                8px
                8px
                0
                0;

            padding:
                0
                16px;

            color:
                var(--text-secondary);

            font-weight: 500;
        }


        .stTabs [aria-selected="true"] {

            color:
                var(--primary) !important;

            font-weight:
                600;

            background:
                var(--primary-soft);
        }


        /* ===============================
           MÉTRICAS
        =============================== */

        [data-testid="stMetric"] {

            background:
                var(--bg-card);

            border:
                1px solid
                var(--border);

            border-radius:
                14px;

            padding:
                18px;

            box-shadow:
                0 1px 3px
                rgba(15, 23, 42, 0.04);
        }


        [data-testid="stMetricValue"] {

            color:
                var(--text-main);

            font-weight:
                700;
        }


        /* ===============================
           FORMULÁRIOS
        =============================== */

        [data-testid="stForm"] {

            background:
                #FFFFFF;

            border:
                1px solid
                var(--border);

            border-radius:
                14px;

            padding:
                20px;

            box-shadow:
                0 1px 3px
                rgba(15, 23, 42, 0.04);
        }


        /* ===============================
           ALERTAS
        =============================== */

        [data-testid="stAlert"] {

            border-radius:
                12px;

            border:
                1px solid
                var(--border);
        }


        /* ===============================
           DIVISORES
        =============================== */

        hr {

            border:
                none;

            border-top:
                1px solid
                var(--border);

            margin:
                1.5rem 0;
        }


        /* ===============================
           CAPTIONS
        =============================== */

        [data-testid="stCaptionContainer"] {

            color:
                var(--text-secondary);
        }


        /* ===============================
           SCROLLBAR
        =============================== */

        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }

        ::-webkit-scrollbar-track {
            background: #F1F5F9;
        }

        ::-webkit-scrollbar-thumb {
            background: #CBD5E1;
            border-radius: 10px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: #94A3B8;
        }

        </style>
        """,
        unsafe_allow_html=True
    )