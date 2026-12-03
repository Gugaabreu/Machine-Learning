import pandas as pd

df = pd.read_csv('clientes_bruto.csv')

# O id não tem importância para o que queremos resolver, então podemos remover essa coluna
# Remover coluna ID
df = df.drop(columns=['id'])

# Procurar por dados ausentes (e, somar quantos ausentes existem por coluna)
print('Dados ausentes')
print(df.isna().sum())
print()

# Procura por registros repetidos e somá-los (tem que ser o registro inteiro duplicado)
print('Dados duplicados (soma)')
print(df.duplicated().sum()) # Ele conta o original e o duplicado, mas ele remove corretamente
print()

# Exibir os registros duplicados
print('Registros duplicados')
print(df[df.duplicated(keep=False)])
print()

# Remover os registros duplicados (mantém a primeira)
df = df.drop_duplicates()

# Corrigindo os registros de cidade
df['cidade'] = (df['cidade']
    .str.strip() # tira espaços
    .str.upper() # tudo maiúsculo
    
     # Corrigindo para siglas, consistência!
    .replace({'SÃO PAULO':'SP', 'Rio': 'RJ', 'SAO PAULO': 'SP'}))

# Substutuindo as idades NaN pela moda das idades (ao fazer com a mediana, dá um valor quebrado)
df['idade'] = df['idade'].fillna(df['idade'].mode()[0])

print(df)