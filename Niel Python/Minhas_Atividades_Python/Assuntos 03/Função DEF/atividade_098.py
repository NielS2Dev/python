def contador (inicio, fim, passo):
    import time
    print(f'Contagem de {inicio} até {fim} pulando de {passo} em {passo}')
    if passo < 0:
        passo = passo * -1 # poderia ser passo *= -1
    if passo == 0:
        passo = 1  
    if fim > inicio:
        for c in range(inicio, fim + 1, passo):
            if c < fim:
                print(f'{c} -> ', end='', flush=True)
                time.sleep(0.2)
            else:
                print(f'{c}')

    elif inicio > fim:
        for c in range(fim, inicio + 1, passo):
            if c < inicio:
                print(f' {c} ->', end='', flush=True)
                time.sleep(0.2)
            elif c == fim:
                print(f' {c}')
    print()


contador(1, 10, 1)
contador(10, 0, 2)

print('Agora é sua vez')
inicio = int(input('Inicio: '))
fim = int(input('Fim:   '))
passo = int(input('Passo:   '))

contador(inicio, fim, passo)


