lista_numeros = list() #Pode ser []
maior = 0
menor = 0

for c in range(0, 5):
    lista_numeros.append(int(input(f'Digite um valor para a posição {c}: ')))
    if c == 0:
        maior = menor = lista_numeros[c]
    else:
        if lista_numeros[c] > maior:
            maior = lista_numeros[c]
        if lista_numeros[c] < menor:
            menor = lista_numeros[c]
print('=-' * 30)
print(lista_numeros)
print(f'O Maior valor digitado foi {maior} nas posições ', end='')
for i, v in enumerate(lista_numeros):
    if v == maior:
        print(f'\033[33m{i}... \033[m', end='')



print(f'\nO Maior valor digitado foi {menor} nas posições ', end='')
for i, v in enumerate(lista_numeros):
    if lista_numeros[i] == menor:
        print(f'\033[32m{i}... \033[m', end='')
    



