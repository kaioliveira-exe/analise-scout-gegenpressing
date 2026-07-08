import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from main import df_centroavantes
print(df_centroavantes)

#Análise estatística
print(df_centroavantes['Tklw+Int+Fls'].describe())
print(df_centroavantes[df_centroavantes['Player'] == 'Igor Thiago'])
mediana_gols = 5
mediana_SoT = 39.5

#Construção do gráfico
plt.figure(figsize=(10,6))

grafico = plt.scatter(df_centroavantes['Gls'], df_centroavantes['SoT%'], c=df_centroavantes['Tklw+Int+Fls'], cmap='plasma', alpha=0.8, edgecolors='black', s=50)
for _, jogador in df_centroavantes.iterrows():
    if jogador['Gls'] >= 25 or jogador['SoT%'] >= 60 or jogador['Tklw+Int+Fls'] >= 100:
        plt.annotate(
            f"{jogador['Player']} ({jogador['Squad']})",
            (jogador['Gls'], jogador['SoT%']),
            xytext=(8, 2),
            textcoords='offset points',
            fontsize=8,
            weight='bold',
            va='center'
        )
plt.axvline(x=mediana_gols, color='red', linestyle='--', linewidth=2, label='Mediana de Gols: 5')
plt.axhline(y=mediana_SoT, color='royalblue', linestyle='--', linewidth=2, label='Mediana de Chutes no Alvo (em %): 39.5')
plt.xlim(0,45)

plt.colorbar(grafico, label='Ações Defensivas (Interceptação + Desarmes + Faltas)')
plt.title('Análise Híbrida de Centroavantes: Eficiência em Gols X Pressão', fontsize=14, pad=15)
plt.xlabel('Gols Marcados', fontsize=12)
plt.ylabel('Chutes no Alvo (em %)', fontsize=12)

plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig('grafico_centroavantes.png')
plt.show()
