primeiro = ''
segundo = ''

primeiro = int(input('primeiro valor:   '))
segundo = int(input('Segundo valor:     '))


start = True

while start:
    print('''[ 1 ] SOMAR
[ 2 ] MULTIPLICAR
[ 3 ] MAIOR
[ 4 ] NOVOS NÚMEROS
[ 5 ] SAIR DO PROGRAMA''')
    tentativa = int(input('Digite sua opção:    '))
    if tentativa == 1:
        print(f'A Soma dos números resulta em \033[32m{primeiro + segundo}\033[m')
    elif tentativa == 2:
        print(f'A Multiplicação entre os valores resulta em \033[32m{primeiro * segundo} \033[m')
    elif tentativa == 3:
        if primeiro > segundo:
            print(f'O Primeiro número {primeiro} é maior que o segundo {segundo} ')
        if segundo > primeiro:
            print(f'O Segundo número {segundo} é maior que o {primeiro}')
    elif tentativa == 4:
        print('Digite novos números')
        primeiro = int(input('Digite o primeiro número novamente:   '))
        segundo = int(input('Digite o segundo número novamente: '))
    elif tentativa == 5:
        start = False
    else:
        print('Opção inválida tente novamente!!!')

print('Programa finalizado!!')


    


