# 📉 Análise de Cancelamento de Clientes

Aplicação desenvolvida para analisar os principais fatores que influenciam o cancelamento de clientes.  
O projeto utiliza análise exploratória de dados (EDA) e visualizações interativas para identificar padrões de churn e gerar insights estratégicos para retenção.

---

## Tecnologias utilizadas

- Python
- Pandas
- Plotly
- Streamlit
- Análise de Dados

---

## Estrutura do projeto

```txt
Analise-cancelamento-clientes
 ┣ assets
 ┃ ┣ previewDashboard.png
 ┃ ┣ previewInsights.png
 ┃ ┗ dashboard-demo.gif
 ┃
 ┣ data
 ┃ ┗ cancelamentos.csv
 ┃
 ┣ notebooks
 ┃ ┗ analise_cancelamentos.ipynb
 ┃
 ┣ app.py
 ┣ requirements.txt
 ┗ README.md
```

---

## Funcionalidades

✔ Dashboard interativo com Streamlit  
✔ Visualização dinâmica dos dados  
✔ Análise exploratória de dados (EDA)  
✔ Identificação de padrões de cancelamento  
✔ Métricas de churn em tempo real  
✔ Geração de insights estratégicos  
✔ Simulação de redução de cancelamento  

---

## Como executar

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Preview

### Dashboard principal

<p align="center">
  <img src="assets/previsaoMain.png" width="800"/>
</p>

---


### Demonstração do projeto

<p align="center">
  <img src="assets/DemoClientes.gif" width="800"/>
</p>

---

## Principais insights

### Contratos mensais possuem maior taxa de cancelamento

Clientes com contrato do tipo **Monthly** apresentaram maior taxa de churn.

---

### Muitas ligações para o suporte aumentam o risco de cancelamento

Clientes com muitas ligações ao call center possuem maior probabilidade de cancelar o serviço.

---

### Clientes com atraso nos pagamentos tendem a cancelar

Clientes com muitos dias de atraso apresentaram forte tendência ao churn.

---

## Estat?stica descritiva e testes de hip?tese

A base cont?m 50.000 clientes, com `cancelou` como alvo bin?rio (0 = permaneceu; 1 = cancelou); 4 registos incompletos s?o removidos pela limpeza, restando 49.996 observa??es e taxa de cancelamento de 56,8%. `CustomerID` ? exclu?do. O notebook apresenta m?dia, mediana, desvio padr?o e IQR para vari?veis num?ricas, al?m de contagens e percentuais de categorias por grupo. Mediana e IQR s?o ?teis para dados assim?tricos ou com valores extremos.

Com ? = 0,05, testes qui-quadrado detectaram associa??o da dura??o do contrato (?? = 9.374,54), assinatura (?? = 23,87) e sexo (?? = 1.651,06) com cancelamento (p < 0,001 em todos). Taxas observadas: **Monthly 100,0% (9.884/9.884)**, **Annual 46,4% (9.354/20.156)** e **Quarterly 45,9% (9.155/19.956)**. O resultado extremo do mensal merece valida??o operacional e contextual antes de atribuir significado ao contrato.

Como m?tricas num?ricas podem ser assim?tricas e incluir valores extremos, usamos Mann?Whitney bilateral. Os grupos diferem em liga??es ao suporte (mediana 5 vs. 1), dias de atraso (15 vs. 10), tempo como cliente (30 vs. 33 meses), frequ?ncia de uso (16 vs. 16), idade (42 vs. 37), gasto total (534 vs. 751,58) e meses desde intera??o (16 vs. 12), todas com p < 0,001. Para reten??o, estes sinais apoiam investigar suporte, atraso e clientes mensais; n?o provam que alterar qualquer fator isoladamente reduza churn.

O dashboard mostra um resumo dos testes. A simula??o de filtros ? explorat?ria e n?o estima o impacto causal de uma campanha; valide interven??es com experimento controlado ou acompanhamento adequado.

## Objetivo do projeto

Projeto desenvolvido para praticar e demonstrar conhecimentos em:

- Análise exploratória de dados
- Limpeza e tratamento de dados
- Visualização de dados
- Construção de dashboards interativos
- Identificação de padrões de comportamento
- Geração de insights estratégicos
- Tomada de decisão baseada em dados

## Autor

Victor Emanoel

GitHub: https://github.com/emanoelsslima-ux

LinkedIn: https://www.linkedin.com/in/victorlimapy