# -*- coding: utf-8 -*-
import pandas as pd
import plotly.express as px
import streamlit as st
from scipy.stats import chi2_contingency, mannwhitneyu

st.set_page_config(
    page_title="Análise de Cancelamento de Clientes",
    layout="wide",
)

# Carregamento e preparação dos dados
tabela = pd.read_csv("data/cancelamentos.csv")
tabela = tabela.drop(columns="CustomerID").dropna()
tabela["cancelou"] = tabela["cancelou"].astype(int)

st.title("Análise de Cancelamento de Clientes")
st.markdown(
    "Dashboard para explorar padrões de cancelamento e apoiar decisões de retenção."
)
st.divider()

# Indicadores principais
total_clientes = len(tabela)
clientes_cancelaram = int(tabela["cancelou"].sum())
taxa_cancelamento = tabela["cancelou"].mean() * 100

col1, col2, col3 = st.columns(3)
col1.metric("Total de clientes", f"{total_clientes:,}".replace(",", "."))
col2.metric("Clientes cancelados", f"{clientes_cancelaram:,}".replace(",", "."))
col3.metric("Taxa de cancelamento", f"{taxa_cancelamento:.1f}%")
st.divider()

# Exploração visual
st.subheader("Análise visual dos dados")
colunas = [col for col in tabela.columns if col != "cancelou"]
coluna_escolhida = st.selectbox("Selecione uma variável", colunas)
grafico = px.histogram(
    tabela,
    x=coluna_escolhida,
    color="cancelou",
    barmode="group",
    text_auto=True,
    labels={"cancelou": "Cancelou", "0": "Não", "1": "Sim"},
    color_discrete_sequence=["#60A5FA", "#F87171"],
)
st.plotly_chart(grafico, use_container_width=True)
st.divider()

# Principais padrões e ações sugeridas
st.subheader("Principais insights")
insights = st.columns(3)
with insights[0]:
    st.markdown("#### Contrato mensal")
    st.write("Nesta base, todos os clientes com contrato mensal cancelaram. Verifique a regra de negócio e priorize a investigação deste grupo.")
    st.caption("Ação sugerida: avaliar benefícios para contratos de maior duração.")
with insights[1]:
    st.markdown("#### Contato com o suporte")
    st.write("Clientes que cancelaram apresentam mais ligações ao call center.")
    st.caption("Ação sugerida: criar acompanhamento para contatos recorrentes.")
with insights[2]:
    st.markdown("#### Atrasos de pagamento")
    st.write("O grupo que cancelou apresenta mais dias de atraso.")
    st.caption("Ação sugerida: oferecer apoio antes que o atraso se prolongue.")
st.divider()

# Simulação de retenção
st.subheader("Simulação de redução de cancelamento")
with st.expander("Evidências estatísticas (α = 0,05)"):
    st.caption(
        "Comparações observacionais entre grupos. Associação ou diferença não demonstra causa; use os resultados para priorizar investigações, não como prova de efeito da intervenção."
    )
    linhas = []
    for coluna in ["duracao_contrato", "assinatura", "sexo"]:
        contingencia = pd.crosstab(tabela[coluna], tabela["cancelou"])
        estatistica, pvalor, _, _ = chi2_contingency(contingencia)
        linhas.append({
            "Variável": coluna,
            "Teste": "Qui-quadrado",
            "Estatística": f"{estatistica:.2f}",
            "p-valor": "< 0,001" if pvalor < 0.001 else f"{pvalor:.3g}",
            "Conclusão": "Associação detectada" if pvalor < 0.05 else "Sem evidência suficiente",
        })
    for coluna in ["ligacoes_callcenter", "dias_atraso", "tempo_como_cliente"]:
        cancelou = tabela.loc[tabela["cancelou"] == 1, coluna]
        permaneceu = tabela.loc[tabela["cancelou"] == 0, coluna]
        estatistica, pvalor = mannwhitneyu(cancelou, permaneceu, alternative="two-sided")
        linhas.append({
            "Variável": coluna,
            "Teste": "Mann–Whitney U",
            "Estatística": f"{estatistica:.2f}",
            "p-valor": "< 0,001" if pvalor < 0.001 else f"{pvalor:.3g}",
            "Conclusão": "Diferença detectada" if pvalor < 0.05 else "Sem evidência suficiente",
        })
    st.dataframe(pd.DataFrame(linhas), hide_index=True, use_container_width=True)
    taxas = pd.crosstab(tabela["duracao_contrato"], tabela["cancelou"], normalize="index")[1] * 100
    st.markdown("**Taxa observada por contrato:** " + " | ".join(f"{k}: {v:.1f}%" for k, v in taxas.items()))
    st.caption(
        "A simulação abaixo aplica filtros a grupos observados. Ela não estima o efeito causal de mudar contrato, suporte ou cobrança."
    )

tabela_filtrada = tabela[
    (tabela["duracao_contrato"] != "Monthly")
    & (tabela["ligacoes_callcenter"] <= 4)
    & (tabela["dias_atraso"] <= 20)
]
nova_taxa = tabela_filtrada["cancelou"].mean() * 100 if len(tabela_filtrada) else 0
st.metric("Taxa no grupo filtrado", f"{nova_taxa:.1f}%", help="Simulação exploratória, não causal.")
st.divider()

st.subheader("Sobre o projeto")
st.markdown(
    "Projeto desenvolvido com Python, Pandas, Plotly e Streamlit. "
    "O objetivo é identificar padrões associados ao cancelamento e apoiar decisões de retenção."
)
