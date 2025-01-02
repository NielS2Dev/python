soma = 0
contador = 0
for c in range(1, 501, 2):
    if c % 3 == 0:
        print(f'{c} ', end='')
        soma += c
        contador += 1

print(f'\n\033[33m a soma de todos esses valores. {soma}\033[m')
print(f'\033[31m A Quantidade de números é {contador}\033[m')