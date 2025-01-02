# Exercício Python 100: Faça um programa que tenha uma lista chamada números e duas funções chamadas 
# sorteia() e somaPar(). A primeira função vai sortear 5 números e vai colocá-los dentro da 
# lista e a segunda função vai mostrar a soma entre todos os valores pares sorteados pela função anterior.
def sorteia (valor):
    import random
    valor = random.randint(1, 9)
    return valor

def somaPar(numeros):
    soma = 0
    for k, v in enumerate(numeros):
        if v % 2 == 0:
            print(f'O Número par é {v}')
            soma = soma + v
    print(f'O Resultado da soma dos números pares é {soma}')

numeros = [] # List


for c in range(5):
    valor_aleatorio = sorteia(5)
    numeros.append(valor_aleatorio)
    print(f'{c} ', end='')
print()

somaPar(numeros)


