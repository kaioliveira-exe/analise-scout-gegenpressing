import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from main import df_goleiro

#Construção do gráfico de barras
media_gols_tomados = 42
mediana = 43
quartil = 51

filtro_gols = df_goleiro['GA'] < media_gols_tomados

goleiros_menos_gols = df_goleiro[filtro_gols].copy()

goleiros_menos_gols = goleiros_menos_gols.sort_values(by='GA')

print(goleiros_menos_gols.head(10))

goleiros = ['Manuel Neuer (Bayern de Munique)',

            'Joan García (Barcelona)',

            'Vanja Milinković-Savić (Napoli)',

            'Michele Di Gregorio (Juventus)',

            'Stole Dimitrievski (Valencia)']

gols_tomados = [20,21,24,25,25]

fig, ax = plt.subplots(figsize=(10, 6))

barras = ax.bar(goleiros, gols_tomados, color="#09427b", alpha=0.8, label='Gols Sofridos')
linha_media = ax.axhline(y=media_gols_tomados, color='red', linestyle='--', linewidth=2, label=f'Média Geral ({media_gols_tomados} gols)')
linha_mediana = ax.axhline(y=mediana, color='black', linestyle='--', linewidth=2, label=f'Mediana Geral: ({mediana} gols)')
linha_quartil = ax.axhline(y=quartil, color='green', linestyle='--', linewidth=2, label=f'Terceiro Quartil Geral: ({quartil} gols)')

ax.set_title('Top 5 Goleiros (mín. 20 jogos) com Menos Gols Sofridos que a Média', fontsize=14, pad=15)
ax.set_xlabel('Goleiros', fontsize=12)
ax.set_ylabel('Total de Gols Sofridos (GA)', fontsize=12)
ax.set_ylim(0, 80) 
ax.grid(axis='y', linestyle=':', alpha=0.6) 
ax.legend(loc='upper right') 
ax.bar_label(barras, padding=3)

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('grafico_goleiros_media.png')
plt.show()

# --------------------------------------------------------------------------------------------------------------------------------------

df_goleiro['Tkl+Int'] = df_goleiro['TklW'] + df_goleiro['Int']
print(df_goleiro.sort_values(by=['Tkl+Int','GA'], ascending=[False, True]).head(10))


#Construção do gráfico de interceptação + divididas ganhas, em comparação ao terceiro quartil
quartil_gk = df_goleiro['Tkl+Int'].quantile(0.75)
goleiros_2 = [
    'Joan García (Barcelona)',
    'Marvin Schwäbe (Köln)',
    'David Raya (Arsenal)',
    'Jean Butez (Como)',
    'Mile Svilar (Roma)'
]
Tkl_Int = [5,4,2,2,2]

fig, ax = plt.subplots(figsize=(10,6))

barras_2 = ax.bar(goleiros_2, Tkl_Int, color='#831D1C', alpha=0.8, label='Interceptações + Desarmes')
linha_media_2 = ax.axhline(y=quartil_gk, color='#0F4C5C', linestyle='--', linewidth=2, label=f'Terceiro Quartil Geral (Q3 = {quartil_gk:.2f})')

ax.set_title('Top 5 Goleiros (mín. 20 jogos) com mais Interceptações + Desarmes', fontsize=14, pad=15)
ax.set_xlabel('Goleiros', fontsize=12)
ax.set_ylabel('Interceptações + Desarmes', fontsize=12)
ax.set_ylim(0,8)
ax.grid(axis='y', linestyle=':', alpha=0.6)
ax.legend()
ax.bar_label(barras_2, padding=3)

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('grafico_goleiros_Tkl_Int.png')
plt.show()

# --------------------------------------------------------------------------------------------------------------------------------------

#Construção do boxplot
fig, ax = plt.subplots(figsize=(10,6))

boxplot = sns.boxplot(y=df_goleiro['Tkl+Int'], color='#831D1C', width=0.4)
boxplot.set_title('Análise de Outliers: Goleiros (mín. 20 jogos) Com Mais Interceptações + Desarmes', fontsize=12, pad=14, weight='bold')
boxplot.set_ylabel('Interceptações + Desarmes', fontsize=12)

q1 = df_goleiro['Tkl+Int'].quantile(0.25)
q3 = df_goleiro['Tkl+Int'].quantile(0.75)
iqr = q3 - q1
limite_superior = q3 + (1.5 * iqr)

outliers_goleiros = df_goleiro[df_goleiro['Tkl+Int'] > limite_superior]
for index, row in outliers_goleiros.iterrows():
    nome_formatado = f"{row['Player']} ({row['Squad']})" 
    ax.text(
        x=0.015,                    
        y=row['Tkl+Int'],              
        s=nome_formatado,        
        fontsize=9, 
        color='blue',
        weight='bold', 
        va='center',               
        ha='left'                  
    )
boxplot.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('boxplot_goleiros.png')
plt.show()