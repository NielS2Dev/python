import time
import random

def sorteia(lista):
    for cont in range(0, 5):
        n = random.randint(0, 10)
        lista.append(n)
        print(f'{n} ', end='', flush=True)
        time.sleep(0.1)
    print()

def somaPar(lista):
    soma = 0
    for valor in lista:
        if valor % 2 == 0:
            soma += valor
    print(f'Somando os valores pares da list {lista}, temos {soma}')
numeros = list()

sorteia(numeros)
somaPar(numeros)