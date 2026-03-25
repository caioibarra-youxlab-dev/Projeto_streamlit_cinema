import streamlit as st
import pandas as pd
import plotly.express as px

# Dados
df = pd.read_csv("archive/filmes.csv")
df.columns = df.columns.str.strip().str.lower()

# ⚙️ Página
st.set_page_config(
    page_title="Dashboard de Filmes",
    page_icon="🔴",
    layout="wide"
)

# =========================
# HEADER
# =========================
with st.container(border=True):
    col1, col2 = st.columns([3, 1])

    with col1:
        st.title(" Dashboard de Filmes")
        st.caption("Análise de bilheteria e lançamentos")

    with col2:
        st.image("cinema.jpg", use_container_width=True)

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("##  Sobre o Dashboard")

        st.markdown("""
        Este dashboard foi desenvolvido para analisar dados de filmes de forma visual e interativa.

        Aqui você poderá explorar informações como bilheteria, evolução ao longo dos anos e identificar
        quais filmes tiveram maior destaque.



        ### Funcionalidades

        -  Visualização de filmes por ano  
        -  Ranking dos filmes com maior bilheteria  
        -  Gráficos interativos  
        -  Busca por nome de filme  
                


        ###  Objetivo

        Transformar dados em informações claras e úteis, facilitando a análise do desempenho dos filmes.




    """)
    with col2:
        st.markdown("""
    <div style="
        background-color:#ff4b4b;
        color:white;
        padding:20px;
        border-radius:15px;
        width:90%;
        font-size:18px;
        font-weight:500;
        margin-top:210px;
        margin-left:50px;
    ">
    Use o menu lateral para filtrar os dados e explorar os gráficos
    </div>
                
    """
                ,unsafe_allow_html=True)
  


