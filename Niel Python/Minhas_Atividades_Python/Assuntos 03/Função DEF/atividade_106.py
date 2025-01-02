c = ('\033[m',          # 0 - sem cor
     '\033[0;30;41m',    # 1 - vermelho
     '\033[0;30;42m',    # 2 - verde
     '\033[0;30;43m',    # 3 - amarelo
     '\033[0;30;44m',    # 4 - azul
     '\033[0;30;45m',    # 5 - roxo
     '\033[0;30;46m',    # 6 - ciano
     '\033[0;30;47m',    # 7 - branco
     '\033[1;30;48m',    # 8 - cinza
     '\033[1;37;49m'     # 9 - branco claro
     )


def ajuda(com):
    titulo(f'Acessando o Manual do comando \'{com}\'', 4)
    print(c[6], end='')
    help(com)
    print(c[0])
    

def titulo (msg, cor = 0):
    tam = len(msg) * 2   
    print(c[cor], end='') 
    print('~' * tam)
    print(f'{msg:^{tam}}')
    print('~' * tam)
    print(c[0], end='')



# main program
while True:
    titulo('SISTEMA DE AJUDA DO NIEL', 1)
    comando = str(input('Função ou Biblioteca > '))
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
titulo('ATÉ LOGO', 1)