try:
    a = int(input('Digite um número inteiro:    '))
except Exception as erro:
    print(f'O Erro foi \033[31m{erro.__class__}\033[m')
    
    

# ValueError
