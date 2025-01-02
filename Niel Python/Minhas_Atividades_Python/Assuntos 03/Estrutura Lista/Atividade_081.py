numeros = list()
total = 0

while True:
    valor = int(input('Digite:  '))
    numeros.append(valor)
    total += 1

    continuar = str(input('Continuar [S/N]: ')).upper()
    if continuar == 'N':
        break

print(f'Você digitou {total}x elementos. Os valores em ordem crescente {numeros}')
numeros.sort(reverse=True)
print(f'Em ordem decrescente são {numeros}')
if 5 in numeros:
    print('Sim a sua lista possuio o valor 5!')
else:
    print('\033[31mSua lista não possui o valor 5\033[m')




