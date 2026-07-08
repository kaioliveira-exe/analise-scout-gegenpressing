import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from main import df_meiocampo_tops

print(df_meiocampo_tops)

#Análise estatística
print(df_meiocampo_tops.describe())
mediana_geral_gols_assist = 9
mediana_geral_intercep_desarmes = 59.5


#Construção do gráfico
plt.figure(figsize=(10,6))
plt.scatter(df_meiocampo_tops['G+A'], df_meiocampo_tops['Tklw+Int'], color='steelblue', alpha=0.8, edgecolors='black', s=80)
for _, jogador in df_meiocampo_tops.iterrows():
    if jogador['Tklw+Int'] > 90 or jogador['G+A'] > 15:
        plt.annotate(
            f"{jogador['Player']} ({jogador['Squad']})",
            (jogador['G+A'], jogador['Tklw+Int']),
            xytext=(8, 2),
            textcoords='offset points',
            fontsize=8,
            weight='bold',
            va='center',
        )
plt.xlim(0,40)
plt.axhline(y=mediana_geral_intercep_desarmes, color='red', linestyle='--', linewidth=2, label='Mediana de Interceptações + Desarmes: 59.5')
plt.axvline(x=mediana_geral_gols_assist, color='forestgreen', linestyle='--', linewidth=2, label='Mediana de Gols + Assistências: 9')

plt.title('Análise Bidimensional do Top 64 Meio-Campistas (mín. 20 jogos)', fontsize=14, pad=15)
plt.xlabel('Participações Diretas em Gols (Gols + Assistências)', fontsize=12)
plt.ylabel('Ações Defensivas Totais (Interceptações + Desarmes)', fontsize=12)

plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig('grafico_meiocampistas.png')
plt.show()
