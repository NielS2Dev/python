pa = int(input('Digite o primeiro termo da PA:  '))
razao = int(input('Digite a razao de sua PA:    '))
enesimo_termo = pa  + (10 - 1) * razao

for c in range(pa, enesimo_termo, razao):
    print(f'{c} -> ', end='')
print('FINALIZANDO!!')
