def frase ( * num):
    frase = 'Controle de terronos'
    print('=' * 54)
    print(f'{frase:.^50}')
    print('=' * 54)
    return num

def área (largura, comprimento):
    área_total = largura * comprimento
    print(f'Área total do terreno é de \033[32m{área_total}\033[m')

frase()

largura = int(input('Qual a largura do seu terreno [Em metros]: '))
comprimento = int(input('Qual o comprimento do seu terreno [Em metros]: '))

área(largura, comprimento)





