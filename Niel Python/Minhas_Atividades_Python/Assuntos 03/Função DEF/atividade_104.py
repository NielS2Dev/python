def leiaint(valor):
    valor_real = str(input(valor))
    while valor_real != int:
        if valor_real.isnumeric():
            break
        else:
            while True:
                print('\033[31mERRO! Digite um número inteiro\033[m')
            

n = leiaint('Digite um número:  ')
print(f'Você acabou de digitar o número {n}')
