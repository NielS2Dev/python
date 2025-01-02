todos_os_numeros = [[], []]


for c in range(5):
    valor = int(input('Digite:  '))
    if valor % 2 == 0:
       todos_os_numeros[0].append(valor)
    else:
        todos_os_numeros[1].append(valor)

todos_os_numeros[0].sort()
todos_os_numeros[1].sort()

print(f'Os números pares são {sorted.todos_os_numeros[0]}')
print(f'Os números ímpares são {sorted.todos_os_numeros[1]}')

