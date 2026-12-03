import pandas as pd
pd.set_option('display.float_format', lambda x: '%.2f' % x) # Formatando a saída

df = pd.read_csv('imoveis.csv')

print(df.head(5))
print()

print(df.describe())
print()

# Qual a média de preços e a mediana?
# Obs: A média é influenciada pelos outliers, já a mediana não.
print(f'Média de preços: {df['preco'].mean(): .2f}, Mediana de preços: {df['preco'].median()}')
print()

# Quantos bairros distintos há?
# Ao usar unique() podemos ver as strings também. O nunique() foca no tamanho em números
print(f' Bairros distintos: {df['bairro'].nunique()}')