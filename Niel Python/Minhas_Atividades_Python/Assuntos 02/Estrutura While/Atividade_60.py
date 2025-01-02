n = int(input('Digite um valor: '))
c = n
f = 1
print(f'Calculando {n}!= ', end='')
while c > 0:
    if c > 1:
        print(f'{c} x ', end='')
    else:
        print(f'{c} = {f}')
    f *= c
    c -= 1