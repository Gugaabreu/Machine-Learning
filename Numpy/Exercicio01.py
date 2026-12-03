import numpy as np

notas = np.array([7.5,4,9,6.5,3,8,5.5,6])

media = notas.mean() # Funcionou, mas melhor usar np.mean(notas)
desvio = notas.std()
maior = notas.max()
menor = notas.min()

# Máscara booleana
acima_media = notas >= 7
qtd_aprov = np.sum(acima_media) # Soma a quantidade de True dos acima_media

abaixo_media = notas < 7 # Agora temos os True para os abaixo da média
qtd_reprov = np.sum(abaixo_media) # Somando os abaixo da média, obtemos os reprovados

print(f'Estatística Geral')
print(f'Média: {media: .2f} | DesvPad: {desvio: .2f} | Maior Nota: {maior} | Menor Nota: {menor}')

print()
print(f'Aprovados: {qtd_aprov}')
print(f'Reprovados: {qtd_reprov}')
