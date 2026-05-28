import pandas as pd
import numpy as np

df_custos = pd.read_csv("./aula13/planilha_de_custos.csv")
# print(df_custos.head())

# totalizando a coluna custo / adicionando uma nova série em uma planilha
df_custos["Custo Total (R$)"] = (   # abrindo parenteses para adicionar parametros
    df_custos["Preco de Compra (R$)"] +
    (df_custos["Preco de Compra (R$)"] * df_custos["Imposto (%)"] / 100) +
    df_custos["Frete (R$)"] +
    df_custos["Taxa Operacional (R$)"]
)

# print(df_custos.head())

print("\nColunas: Produto e Total")
print(50 * "-")
print(df_custos[["Produto", "Custo Total (R$)"]].head())

# Medias de Tendência Central
array_custo_total = np.array(df_custos["Custo Total (R$)"])
# print(array_custo_total)

# Média
media = np.mean(array_custo_total)

# Mediana / podendo ser entre uma serie impár(número exato ao meio da ordem) ou numa série par(média entre os dois números centrais)
mediana = np.median(array_custo_total)

print("\nMédias de Tendência Central")
print(50 * "-")
print(f"\nMédia: {media:.2f}")
print(f"\nMediana: {mediana:.2f}")

# Medidas de Posição
#Calculando o Quartil
q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print("\nMedidas de posição (Quartil)")
print(50 * "-")
print(f"\nQ1: {q1:.2f}")
print(f"\nQ2: {q2:.2f}")
print(f"\nQ3: {q3:.2f}")

# Filtro de Data Frame
print("\nMenores Custos")
print(50 * "-")
print(df_custos[df_custos["Custo Total (R$)"] < q1])

print("\Maiores Custos")
print(50 * "-")
print(df_custos[df_custos["Custo Total (R$)"] > q3])