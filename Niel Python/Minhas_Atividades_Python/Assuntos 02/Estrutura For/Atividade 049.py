tabuada = int(input('Digite um número para fazermos a tabuada: '))

for c in range(1, 10, 1):
    calculo = tabuada * c
    print(f'{tabuada} x {c} == \033[32m{calculo}\033[m')
    
