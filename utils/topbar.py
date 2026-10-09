import streamlit as st


def render_topbar(usuario):

    nome = usuario["nome"]
    perfil = usuario["perfil"]

    st.markdown(
        f"""
        <style>

        /* ==========================================
           MENU HORIZONTAL
        ========================================== */

        div[role="radiogroup"] {{
            gap: 8px;
        }}

        div[role="radiogroup"] label {{
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 9px;
            padding: 7px 14px;
            transition: all 0.2s ease;
        }}

        div[role="radiogroup"] label:hover {{
            border-color: #2563EB;
            background: #EFF6FF;
        }}

        div[role="radiogroup"] label:has(input:checked) {{
            background: #2563EB;
            border-color: #2563EB;
        }}

        div[role="radiogroup"] label:has(input:checked) p {{
            color: white !important;
            font-weight: 600;
        }}


        /* ==========================================
           TOPBAR
        ========================================== */

        .irmac-topbar {{
            position: fixed;

            top: 0;
            left: 0;
            right: 0;

            height: 72px;

            background: #FFFFFF;

            border-bottom: 1px solid #E2E8F0;

            display: flex;
            align-items: center;
            justify-content: space-between;

            padding: 0 32px;

            z-index: 9999;

            box-shadow:
                0 1px 3px rgba(15, 23, 42, 0.05),
                0 4px 12px rgba(15, 23, 42, 0.03);
        }}


        /* ==========================================
           LOGO
        ========================================== */

        .irmac-logo {{
            display: flex;
            align-items: center;
            gap: 10px;

            font-size: 20px;
            font-weight: 700;

            color: #0F172A;

            letter-spacing: -0.4px;
        }}


        .irmac-logo-icon {{
            width: 36px;
            height: 36px;

            display: flex;
            align-items: center;
            justify-content: center;

            border-radius: 10px;

            background: #2563EB;

            color: white;

            font-size: 18px;
        }}


        /* ==========================================
           BUSCA
        ========================================== */

        .irmac-search {{
            width: 420px;
            height: 42px;

            background: #F8FAFC;

            border: 1px solid #E2E8F0;

            border-radius: 10px;

            display: flex;
            align-items: center;

            padding: 0 15px;

            color: #64748B;

            font-size: 14px;
        }}


        /* ==========================================
           ÁREA DO USUÁRIO
        ========================================== */

        .irmac-user-area {{
            display: flex;
            align-items: center;

            gap: 20px;
        }}


        .irmac-notification {{
            width: 38px;
            height: 38px;

            border-radius: 10px;

            display: flex;
            align-items: center;
            justify-content: center;

            background: #F8FAFC;

            border: 1px solid #E2E8F0;

            font-size: 17px;

            cursor: pointer;
        }}


        .irmac-user {{
            display: flex;
            align-items: center;

            gap: 10px;
        }}


        /* ==========================================
           AVATAR
        ========================================== */

        .irmac-avatar {{
            width: 38px;
            height: 38px;

            background: #EFF6FF;

            color: #2563EB;

            border-radius: 50%;

            display: flex;
            align-items: center;
            justify-content: center;

            font-weight: 700;

            border: 1px solid #DBEAFE;
        }}


        /* ==========================================
           USUÁRIO
        ========================================== */

        .irmac-user-info {{
            line-height: 1.25;
        }}


        .irmac-user-name {{
            font-size: 14px;

            font-weight: 600;

            color: #0F172A;
        }}


        .irmac-user-role {{
            font-size: 12px;

            color: #64748B;

            margin-top: 2px;
        }}


        /* ==========================================
           CONTEÚDO DO STREAMLIT
        ========================================== */

        .block-container {{
            padding-top: 105px;
        }}


        /* ==========================================
           RESPONSIVO
        ========================================== */

        @media (max-width: 900px) {{

            .irmac-search {{
                display: none;
            }}

            .irmac-user-role {{
                display: none;
            }}

        }}

        </style>


        <div class="irmac-topbar">

            <div class="irmac-logo">

                <div class="irmac-logo-icon">
                    ⚙
                </div>

                <span>
                    IRMAC ERP
                </span>

            </div>


            <div class="irmac-search">
                🔍 &nbsp; Buscar clientes, pedidos, produtos...
            </div>


            <div class="irmac-user-area">

                <div class="irmac-notification">
                    🔔
                </div>


                <div class="irmac-user">

                    <div class="irmac-avatar">
                        {nome[:1].upper()}
                    </div>

                    <div class="irmac-user-info">

                        <div class="irmac-user-name">
                            {nome}
                        </div>

                        <div class="irmac-user-role">
                            {perfil}
                        </div>

                    </div>

                </div>

            </div>

        </div>
        """,
        unsafe_allow_html=True
    )