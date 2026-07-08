import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from main import df_defensores, top10_defensores

print(top10_defensores)

#Análise estatística
print(df_defensores.describe())

#Dados exploratórios
media_e_mediana = 49
primeiro_quartil = 36
terceiro_quartil = 61

#Criação do gráfico
defensores = []

#Obtenção da lista de defensores
for player, squad in zip(top10_defensores['Player'], top10_defensores['Squad']):
    nome = f"{player} ({squad})"
    defensores.append(nome)
#Remoção do jogador James Garner pois ele é meio-campista
defensores.pop(0)

interceptacoes_desarmes = [120,120,113,107,104,101,100,100,98,94]

fig, ax = plt.subplots(figsize=(10,6))

barras = ax.bar(defensores, interceptacoes_desarmes, color='steelblue', alpha=0.8, label='Interceptações + Desarmes')
linha_media_e_mediana = ax.axhline(y=media_e_mediana, color='red', linestyle='--', linewidth=2, label=f'Média Geral de Interceptações + Desarmes: {media_e_mediana}')
linha_primeiro_quartil = ax.axhline(y=primeiro_quartil, color='orange', linestyle='--', linewidth=2, label=f'Primeiro Quartil Geral: {primeiro_quartil}')
linha_terceiro_quartil = ax.axhline(y=terceiro_quartil, color='green', linestyle='--', linewidth=2, label=f'Terceiro Quartil Geral: {terceiro_quartil}')

ax.set_title('Top 10 Defensores (mín. 20 jogos) com Mais Interceptações + Desarmes', fontsize=14, pad=15)
ax.set_xlabel('Defensores', fontsize=12)
ax.set_ylabel('Interceptações + Desarmes', fontsize=12)
ax.set_ylim(0, 160)
ax.grid(axis='y', linestyle=':', alpha=0.6)
ax.legend(loc='upper right')
ax.bar_label(barras, padding=3)
ax.set_xticklabels(defensores, rotation=45, ha='right')

plt.tight_layout()
plt.savefig('grafico_defensores.png')
plt.show()
