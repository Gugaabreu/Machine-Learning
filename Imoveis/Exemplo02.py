import pandas as pd
pd.set_option('display.float_format', lambda x: '%.2f' % x) # Formatando a saída

df = pd.read_csv('imoveis.csv')

# Qual bairro tem o maior PREÇO médio?
# Explicação: Agrupamos por bairro e depois fazemos a média de preço, esse resultado será
# armazenado em uma variável chamada "preço médio".
preco_medio = df.groupby('bairro')['preco'].mean()
print(f'Bairro com o maior preço médio: {preco_medio.idxmax()} --> {preco_medio.max()}')
print()

# Crie a coluna --> preco_m2 = preco / area_m2
df['preco_m2'] = df['preco'] / df['area_m2']
indice = df['preco_m2'].idxmax()
print(df.loc[indice])