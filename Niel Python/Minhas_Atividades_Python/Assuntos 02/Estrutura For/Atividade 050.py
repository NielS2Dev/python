contador = 0

for c in range(0, 6):
    digite = int(input('Digite um número:   '))
    if digite % 2 == 0:
        contador += digite

print(f'\033[32mVocê digitou um total de 6x números e sua soma resulta em {contador} \033[m')
