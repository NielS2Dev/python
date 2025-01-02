from random import randint 
lista = list()
cont = 0

while True:
    num = randint(0, 60)
    if num not in lista:
        lista.append(num)
        cont += 1
    
    if cont == 6:
        break

print(f'Números sorteados foram {lista}')
