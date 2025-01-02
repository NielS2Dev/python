import random
num = random.randint(0, 10)
tentativas_total = 0

tentativa = int(input('Qual número entre 0 e 10 você acha que o sistema escolheu:    '))
tentativas_total += 1

while tentativa != num:
    tentativa = int(input('\033[31mVocê errou!! Tente novamente:\033[m    '))
    tentativas_total += 1

print(f'Você acertou!! O Número escolhido foi {num}. Parabéns, você precisou de {tentativas_total}x tentativas.')
