try:
    a = int(input('Numerador:   '))
    b = int(input('Denominador:   '))
    r = a / b
# except:
#    print('Infelizmente tivemos um problema...')
except Exception as erro:
    print(f'O Tipo de erro foi \033[31m{erro}\033[m da classe \033[32m{erro.__class__}\033[m')
else:   
    print(f'O Resultado é {r:.1f}')
finally:
    print('Volte sempre!')
