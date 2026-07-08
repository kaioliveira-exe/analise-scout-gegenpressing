# analise-scout-gegenpressing
Atividade da disciplina de Análise Exploratória de Dados: projeto de Football Analytics focado na identificação e recrutamento de atletas para o sistema Gegenpressing

## Visão Geral do Projeto

Esse projeto, parte da disciplina de Análise Exploratória de Dados do curso de Estatística da UFC, tem como objetivo simular o uso da análise de dados e scouting no contexto do futebol. A ideia é montar um time de 11 titulares numa formação 4-3-3 onde cada jogador seja adaptado ao modelo tático 'gegenpressing', marcado pela pressão, combate físico e transições ofensivas. Para isso, foi feita uma análise estatística dos jogadores, levando em conta suas qualidades nos principais atributos da posição e naqueles exigidos pelo 'gegenpressing', como interceptações e desarmes. 

## Metodologia

Os dados foram obtidos a partir do dataset 'Football Players Stats (2025-2026)' (https://www.kaggle.com/datasets/hubertsidorowicz/football-players-stats-2025-2026/data), que reúne informações e estatísticas dos jogadores das 5 principais ligas européias durante a temporada 2025-2026. O dataset é dividido em duas tabelas, uma 'light' e uma mais completa, com mais colunas. 

O fluxo do trabalho foi essencialmente filtrar os jogadores e realizar a análise estatística a partir da biblioteca Pandas e, após isso, construir os gráficos com as bibliotecas Matplotlib e Seaborn. Para garantir a relevância estatística e evitar distorções causadas por atletas com pouca minutagem, aplicou-se um filtro mantendo apenas jogadores com, no mínimo, 20 partidas jogadas (‘MP ‘ >= 20). Além disso, o dataset original foi filtrado em dataframes específicos para cada posição do campo (goleiros, defensores, meio-campistas e atacantes).

## Tecnologias e Bibliotecas Utilizadas

* **Python:** Linguagem base de todo o desenvolvimento
* **Pandas:** Manipulação, filtragem, tratamento de dados e cálculo de medidas estatísticas descritivas (via função `describe()`)
* **Matplotlib & Seaborn:** Construção de visualizações gráficas (Boxplots, Gráficos de Dispersão e Análise Multivariada)

## Como Executar o Projeto

Abra o terminal do computador e execute os seguintes comandos sequencialmente para clonar o repositório, instalar as bibliotecas e rodar o projeto localmente:

```bash
# 1. Clonar o repositório para a sua máquina
git clone [https://github.com/seu-usuario/analise-scout-gegenpressing.git](https://github.com/seu-usuario/analise-scout-gegenpressing.git)

# 2. Entrar na pasta do projeto
cd analise-scout-gegenpressing

# 3. Instalar as bibliotecas necessárias
pip install pandas matplotlib seaborn notebook

# 4. Iniciar o ambiente do Jupyter Notebook
jupyter notebook
