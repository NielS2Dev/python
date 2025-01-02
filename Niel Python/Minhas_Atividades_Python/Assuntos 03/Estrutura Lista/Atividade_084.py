temp = []
todo_mundo = list()
mai = 0
men = 0

while True:
    nome = str(input('Nome: '))
    peso = float(input('Peso: '))
    temp.append(nome)
    temp.append(peso)

    if len(todo_mundo) == 0:
        mai = men = temp[1]
    else:
        if temp[1] > mai:
            mai = temp[1]
        if peso < men:
            men = peso
    todo_mundo.append(temp[:])
    temp.clear()

    continuar = str(input('Quer continuar [S/N]:  ')).upper()
    if continuar == 'N':
        break

print(f'Ao todo você cadastrou {len(todo_mundo)}x pessoas.')
print(f'O Maior peso foi de {mai}Kg')
for p in todo_mundo:
    if p[1] == mai:
        print(f'{p[0]}... ', end='')
print()

print(f'O Menor peso foi de {men}Kg ',)
if p in todo_mundo:
    if p[1] == men:        
        print(f'{p[0]}... ', end='')
        