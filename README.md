# IRMAC ERP

Sistema de gestão operacional desenvolvido em Python com Streamlit e PostgreSQL.

## Estrutura do projeto

```text
irmac-erp/
├── app.py              # Ponto de entrada da aplicação Streamlit
├── core/
│   ├── auth.py         # Autenticação de usuários
│   └── database.py     # Conexão e criação das tabelas
├── modules/            # Telas e funcionalidades do sistema
│   ├── dashboard.py
│   ├── estoque.py
│   ├── vendas.py
│   ├── compras.py
│   ├── expedicao.py
│   ├── financeiro.py
│   ├── permissoes.py
│   └── relatorios.py
├── utils/              # Estilos, permissões e componentes de interface
├── scripts/            # Scripts administrativos e de carga inicial
└── requirements.txt
```

## Como executar

1. Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure o PostgreSQL e defina as variáveis de ambiente da conexão.
   Apenas `DB_PASSWORD` é obrigatória; as demais têm valores padrão para
   desenvolvimento local (`localhost`, `5432`, `irmac_erp` e `postgres`).

   ```bash
   export DB_HOST=localhost
   export DB_PORT=5432
   export DB_NAME=irmac_erp
   export DB_USER=postgres
   export DB_PASSWORD="sua-senha"
   ```

   No Streamlit Cloud, defina as mesmas chaves em **Settings → Secrets**.

   > Nunca publique senhas ou outras credenciais no repositório.

4. Execute a aplicação a partir da raiz do projeto:

   ```bash
   streamlit run app.py
   ```

## Scripts administrativos

Execute os scripts como módulos, também a partir da raiz do projeto:

```bash
python -m scripts.criar_admin
python -m scripts.criar_estoque_exemplo
python -m scripts.criar_dados_compras_pedidos
python -m scripts.verificar_usuarios
```
