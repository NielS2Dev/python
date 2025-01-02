# Está incompleto, fiz para aprender como usar a lógica dos "not" "False

import random
computador = random.randint(0, 10)
print('Escolha um número entre 0 e 10 e veja se você acertou!')
acertou = False
while not acertou:
    jogador = int(input('Qual é seu palpite:    '))
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador: 
            print('Mais... Tente uma vez.')
        elif jogador > computador:
            print('Menos... Continue tentando...')
print('Você acertou corno. ')
