from ast import And

from matplotlib.lines import lineStyles
from matplotlib.pyplot import xlabel
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('players_data-2025_2026.csv')
df_light = pd.read_csv('players_data_light-2025_2026.csv')

#Filtragem do dataframe contendo apenas os jogadores que atuaram no mínimo 900 minutos durante a temporada 25/26
df = df[df['MP'] >= 20].copy()

#Filtrando apenas os goleiros do dataframe
df_goleiro = df[df['Pos'].str.contains('GK', na=False)]
colunas_goleiro = [
    'Player',
    'Squad',
    'Comp',
    'Age',
    'GA', 
    'GA90', 
    'SoTA', 
    'Saves', 
    'Save%', 
    'CS', 
    'CS%', 
    'TklW', 
    'Int'
]
df_goleiro = df_goleiro[colunas_goleiro]


#Filtrando defensores do dataframe
df_defensores = df[df['Pos'].str.contains('DF', na=False)]
colunas_defensores = [
    'Player',
    'Pos',
    'Squad',
    'Comp',
    'Age',
    'TklW', 
    'Int',
]
df_defensores = df_defensores[colunas_defensores]
df_defensores['Tklw+Int'] = df_defensores['TklW'] + df_defensores['Int']
top10_defensores = (df_defensores.sort_values(by='Tklw+Int', ascending=False).head(11))


#Filtrando os meio-campistas
df_meiocampo = df[df['Pos'].str.contains('MF', na=False)]
colunas_meiocampo = [
   'Player',
    'Pos',
    'Squad',
    'Comp',
    'Age',
    'TklW', 
    'Int',
    'Gls',
    'Ast',
    'G+A',
    'Crs' 
]
df_meiocampo = df_meiocampo[colunas_meiocampo]
df_meiocampo['Tklw+Int'] = df_meiocampo['TklW'] + df_meiocampo['Int']

terceiro_quartil_intercep_desarmes = 50
terceiro_quartil_gols_assist = 7
print('-'*150)
df_meiocampo_tops = df_meiocampo[
    (df_meiocampo['G+A'] >= terceiro_quartil_gols_assist) &
    (df_meiocampo['Tklw+Int'] >= terceiro_quartil_intercep_desarmes)
]


#Filtrando os atacantes do dataframe
df_atacantes = df[df['Pos'].str.contains('FW', na=False)]
colunas_atacantes = [
    'Player',
    'Pos',
    'Squad',
    'Comp',
    'Age',
    'TklW', 
    'Int',
    'Gls',
    'Ast',
    'G+A',
    'Crs',
    'Sh',
    'SoT', 
    'SoT%', 
    'Sh/90', 
    'SoT/90', 
    'G/Sh', 
    'G/SoT',
    'Fls'
]
df_atacantes = df_atacantes[colunas_atacantes]
df_atacantes['Tklw+Int+Fls'] = df_atacantes['TklW'] + df_atacantes['Int'] + df_atacantes['Fls']

#Filtrando os melhores pontas e melhores centroavantes
mediana_cruzamentos = df_atacantes['Crs'].median()
df_pontas = df_atacantes[df_atacantes['Crs'] >= mediana_cruzamentos]
df_centroavantes = df_atacantes[df_atacantes['Crs'] <= mediana_cruzamentos]

terceiro_quartil_intercep_desarmes_faltas_pontas = df_pontas['Tklw+Int+Fls'].quantile(0.75)
terceiro_quartil_l_gols_assist_pontas = df_pontas['G+A'].quantile(0.75)

df_tops_pontas = df_pontas[
    (df_pontas['Tklw+Int+Fls'] >= terceiro_quartil_intercep_desarmes_faltas_pontas) &
    (df_pontas['G+A'] >= terceiro_quartil_l_gols_assist_pontas)
]

terceiro_quartil_intercep_desarmes_faltas_centroavantes = df_centroavantes['Tklw+Int+Fls'].quantile(0.75)
terceiro_quartil_gols_centroavantes = df_centroavantes['Gls'].quantile(0.75)

