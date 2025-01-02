valores = []


while True:
    novo = int(input('Digite:   '))
    if novo == 999:
        break

    if novo not in valores:
        valores.append(novo)
    else:
        print('Número ja existente.')

print(f'{valores}')