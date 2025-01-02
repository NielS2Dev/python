def fatorial(numero = 0, show = False):
    cont = 0
    tudo = 1
    if show:
        while cont < numero:
            cont += 1
            if cont < (numero):
                print(f'{cont} x ', end='')  
            else:
                print(f'{cont} = ', end='')                                                                                                                                                     
            tudo *= cont
        print(f'{tudo}')
    else:
        while cont < numero:
            cont += 1
            tudo *= cont

    print(f'\n Resultado é {tudo}')


fatorial(5, True)