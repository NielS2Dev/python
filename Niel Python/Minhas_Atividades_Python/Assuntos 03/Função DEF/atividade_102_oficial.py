def fatorial (n , show = True):
    '''
    > calculo de fatorial
    : n é o numero do numer ofatorial
    show é o se estiver True mostra o calculo
    False não mostrará o calculo xD
    
    
    '''
    f = 1
    for c in range(n, 0, -1):
        if show:
            print(c, end='')
            if c > 1:
                print(f' x ', end='')
            else:
                print(' = ', end='')
        f *= c
    return f

print(fatorial(5, False))

print(fatorial.__doc__)
