
import streamlit as st
import pandas as pd

# Carregar os dados do Excel
@st.cache_data
def carregar_dados():
    xls = pd.ExcelFile("e8fc5838-2914-420e-9d15-828e68c057df.xlsx")
    dados = {sheet: xls.parse(sheet) for sheet in xls.sheet_names}
    return dados

dados = carregar_dados()

# Título do App
st.title("Analisador de Investimento")

# Navegação por abas
aba = st.sidebar.radio("Seleciona uma seção:", [
    "Resumo do Projeto",
    "Projeções Financeiras",
    "Análise de Viabilidade",
    "Análise SWOT",
    "Relatórios"
])

# Aba: Resumo do Projeto
if aba == "Resumo do Projeto":
    st.header("Resumo do Projeto")
    empresa_df = dados.get("Empresa")
    projeto_df = dados.get("Projecto")

    if empresa_df is not None:
        st.subheader("Dados da Empresa")
        st.dataframe(empresa_df)

    if projeto_df is not None:
        st.subheader("Dados do Projeto")
        st.dataframe(projeto_df)

# Aba: Projeções Financeiras
elif aba == "Projeções Financeiras":
    st.header("Projeções Financeiras")
    produtos_df = dados.get("Produtos e Produção")
    financiamento_df = dados.get("Pl. Financiamento")

    if produtos_df is not None:
        st.subheader("Produtos e Produção")
        st.dataframe(produtos_df)

    if financiamento_df is not None:
        st.subheader("Plano de Financiamento")
        st.dataframe(financiamento_df)

# Aba: Análise de Viabilidade
elif aba == "Análise de Viabilidade":
    st.header("Análise de Viabilidade")
    indicadores_df = dados.get("Indicadores")
    if indicadores_df is not None:
        st.subheader("Indicadores de Desempenho")
        st.dataframe(indicadores_df)

# Aba: Análise SWOT
elif aba == "Análise SWOT":
    st.header("Análise SWOT")
    swot_df = dados.get("Análise SWOT")
    if swot_df is not None:
        st.dataframe(swot_df)

# Aba: Relatórios
elif aba == "Relatórios":
    st.header("Exportação de Relatórios")
    st.write("(Funcionalidade em desenvolvimento)")
