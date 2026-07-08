import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from main import df_tops_pontas

print(df_tops_pontas)

#Análise estatística
print(df_tops_pontas.describe())
mediana_Tklw_Int_Fls = 73.5
mediana_gols_assist = 12


#Construção do gráfico

plt.figure(figsize=(10,6))

plt.scatter(df_tops_pontas['G+A'], df_tops_pontas['Tklw+Int+Fls'], color='steelblue', alpha=0.8, edgecolors='black', s=80)
for _, jogador in df_tops_pontas.iterrows():
    if jogador['Tklw+Int+Fls'] >= mediana_Tklw_Int_Fls and jogador['G+A'] >= mediana_gols_assist:
        plt.annotate(
            f"{jogador['Player']} ({jogador['Squad']})",
            (jogador['G+A'], jogador['Tklw+Int+Fls']),
            xytext=(8, 2),
            textcoords='offset points',
            fontsize=8,
            weight='bold',
            va='center',
        )
plt.axhline(y=mediana_Tklw_Int_Fls, color='crimson', linestyle='--', linewidth=2, label='Mediana de Interceptações + Desarmes + Faltas: 80.1')
plt.axvline(x=mediana_gols_assist, color='darkorange', linestyle='--', linewidth=2, label='Mediana de Gols + Assistências: 13.4')
plt.xlim(10,25)


plt.title('Análise Bidimensional do Top 20 Pontas (mín. 20 jogos)', fontsize=14, pad=15)
plt.xlabel('Participações Diretas em Gols (Gols + Assistências)', fontsize=12)
plt.ylabel('Ações Defensivas Totais (Interceptações + Desarmes)', fontsize=12)

plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig('grafico_top_pontas.png')
plt.show()
