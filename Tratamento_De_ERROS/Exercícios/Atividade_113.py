def leiaint(msg):
    while True:
        try:
            n = int(input(msg))
        except (ValueError, TypeError):
            print('\033[31mERRO! Digite um número inteiro válido!\033[m')
            continue #Joga para o while novamente.
        except KeyboardInterrupt:
            print('\033[33mEntada de dados interrompiada pelo usuário.\033[m')
            return 0
        else:
            return n


def leiafloat(msg):
    while True:
        try:
            n = float(input(msg))  
        except (ValueError, TypeError):
            print(f'\033[31mERRO! Por favor digite um número real válido\033[m')
            continue
        except KeyboardInterrupt:
            print(f'\033[32mUsúario preferiu não digitar esse número:\033[m')
            return 0
        else:
            return n


n = leiaint('Digite um número:  ')
print(f'Você acabou de digitar o número {n}')
