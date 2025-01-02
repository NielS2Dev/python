def somar (a = 0, b = 0, c= 0):
    """
    A, B E C SÃO PARÂMETROS OPCIONAIS.
    """
    s = a + b + c
    print(f'A Soma resulta em {s}')


print(somar.__doc__)
# ou
print('\033[32m~\033[m' * 20)

help(somar)


somar(5, 4, 8)