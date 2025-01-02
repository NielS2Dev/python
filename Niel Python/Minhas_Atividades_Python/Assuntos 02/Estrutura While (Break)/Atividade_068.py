import random
contador_de_vitorias = 0   
print('PAR OU IMPAR!')

while True:
    computador = random.randint(1, 10)
    print(computador)
    
    valor = int(input('Diga um valor:   '))
    escolha = str(input('Você quer Par ou Impar [P/I]:  ')).upper()
    soma = valor + computador
    if escolha == 'P':
        if soma % 2 == 0:
            print(f'Você jogou {valor} e o computador {computador}. Total de {soma} DEU PAR')
            print('\033[32mVOCÊ VENCEU!\033[m')
            contador_de_vitorias += 1
        else:
            print(f'Você jogou {valor} e o computador {computador}. Total de {soma} deu IMPAR')
            print('\033[31mVOCê PERDEU!\033[m')
            break
    elif escolha == 'I':
        if soma % 2 == 0:
            print(f'Você jogou {valor} e o computador {computador}.  Total de soma {soma} DEU PAR')
            print('\033[31mVOCE PERDEU\033[m')
            break
        else:
            print(f'Você jogou {valor} o computador {computador}. Total de {soma} DEU IMPAR')
            print('\033[32mVOCÊ VENCEU!!\033[m')
            contador_de_vitorias += 1
print('JOGO FINALIADO!!')
print(f'Você venceu {contador_de_vitorias}x consecutivas.')

    