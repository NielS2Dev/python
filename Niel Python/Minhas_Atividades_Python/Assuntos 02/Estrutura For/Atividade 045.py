# Jogo  Jokenpô ou Pedra Papel e Tesoura
import random

itens = ('pedra', 'papel', 'tesoura')
computador = random.randint(0,  2)


print(f'O Computador escolheu {itens[computador]}')
print(''' Suas opções
[0] - Pedra
[1] - Papel
[2] - Tesoura ''')

escolha = int(input('Escolha uma das opções:    '))

