lista = []

for c in range(0, 5):
    n = int(input('Digite:  '))
    if c == 0:
        lista.append(9)
    elif n > lista[-1]:
        lista.append(n)
        print(f'Adicionado ao final da lista....')
    else:
        pos = 0
        while pos < len(lista):
            if n <= lista[pos]:
                lista.insert(pos, n)
                print(f'Adicionado na posição {pos}')
                break
            pos = pos + 1

print(f'Os valores digitados foram {lista}')