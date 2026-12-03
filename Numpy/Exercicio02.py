import numpy as np

# Matriz com 4 linhas e 2 colunas (tamanho e preço)
'''
60M² 320Mil
90M² 540Mil
120M² 700Mil
150M² 980Mil
'''
m = np.array([[60,320000],[90,540000],[120,700000],[150,980000]])

# Cálculo vetorizado, dividir a primeira coluna com a segunda
preco_m2 = m[:, 1] / m[:, 0] # Pegue tudo da 2° (1) coluna e divida com tudo da 1° (0)

print(f'{preco_m2}')