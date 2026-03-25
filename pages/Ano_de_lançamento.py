import pandas as pd
import streamlit as st
import plotly.express as px
from streamlit_searchbox import st_searchbox

st.set_page_config(
    page_title="Informações Filmes",
    page_icon="🔴",
    layout="wide"
)

# Carregar dados
df = pd.read_csv("archive/filmes.csv")
df.columns = df.columns.str.strip().str.lower()

# ---------------------------------------------------
# FILTRO POR GÊNERO
# ---------------------------------------------------

st.title("Filmes por Gênero")

generos = df['genero'].dropna().unique()

genero = st.selectbox(
    "Escolha um gênero:",
    options=["Selecione um gênero"] + list(generos)
)

if genero != "Selecione um gênero":

    df_filtrado = df[df['genero'] == genero].copy()

    st.subheader(f"Filmes de {genero}")

    # ---------------------------------------------------
    # GRÁFICO
    # ---------------------------------------------------

    df_ano_qtd = df_filtrado.groupby("ano_lancamento").size().reset_index(name="quantidade")

    fig = px.bar(
        df_ano_qtd,
        x="ano_lancamento",
        y="quantidade",
        title=f"Filmes de {genero} por ano",
        color_discrete_sequence=["#dd0000"]
    )

    fig.update_layout(
        plot_bgcolor="#F0D1D1",
        paper_bgcolor="#F0D7D7",
        font_color="#FF0000",
        yaxis_title="Quantidade",
        xaxis_title="Ano de lançamento"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ---------------------------------------------------
    # TABELA (SEM ALTERAR df_filtrado)
    # ---------------------------------------------------

    df_exibir = df_filtrado.copy()

    df_exibir.columns = [
        "Nome do Filme","Gênero","Ano de Lançamento","Duração",
        "Nota","Bilheteria","Orçamento",
        "País","Classificação","Streaming"
    ]

    st.dataframe(df_exibir, use_container_width=True, hide_index=True)

    # ---------------------------------------------------
    # BUSCA FILTRADA
    # ---------------------------------------------------

st.divider()
st.title("Buscar Filme")
st.write("")

def buscar_filme(searchterm: str) -> list[str]:
    if not searchterm:
        return []
    
    resultados = df[
        df['nome_filme'].str.contains(searchterm, case=False, na=False)
    ]
    return resultados['nome_filme'].head(10).tolist()

filme_selecionado = st_searchbox(
    buscar_filme,
    placeholder="Digite o nome do filme...",
    key="searchbox_filmes"
)

if filme_selecionado:

    filme_match = df[
        df['nome_filme'] == filme_selecionado
    ]

    if not filme_match.empty:
        filme_info = filme_match.iloc[0]

        st.subheader(f"{filme_info['nome_filme']}")
        st.write(f"Ano: {filme_info['ano_lancamento']}")
        st.write(f"Gênero: {filme_info['genero']}")
        st.write(f"Nota: {filme_info['nota_imdb']}")
        st.write(f"Bilheteria: {filme_info['bilheteria_milhoes']} Mi")
    else:
        st.error("Filme não encontrado nesse gênero")

else:
    st.error("Selecione um gênero para ver os dados")