import pandas as pd

df = pd.read_csv('imoveis_completo.csv')

print(df.head())
print()

# Não tem (), mostra quantas linhas e colunas o df tem (respectivamente)
print(f'Quantidade de linhas e colunas: {df.shape}')
print()

# Normalizando com o método min max
# Criando uma nova coluna           O min() ou o max() do pandas funciona assim -> df['col'].min()
df['area_m2_min_max'] = (df['area_m2'] - df['area_m2'].min()) / (df['area_m2'].max() - df['area_m2'].min())

# Normalizando com o método z-score
df['area_m2_zscore'] = (df['area_m2'] - df['area_m2'].mean()) / df['area_m2'].std()

print('Dataframe com as colunas novas:')
print(df.head())
print()

print('Descrição estatística')
print(df.describe())
print()

# Conta quantas vezes cada bairro aparece na base
print(df['bairro'].value_counts())
print()

# Criando dummies para bairro (para o modelo entender)
print('Dummies dos bairros:')
df = pd.get_dummies(df, columns=['bairro'], dtype=int) # Para atribuir como 0 e 1
print(df.head())