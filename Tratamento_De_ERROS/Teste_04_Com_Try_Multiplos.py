try:
    a = int(input('Numerador:   '))
    b = int(input('Denominador:   '))
    r = a / b
# except:
#    print('Infelizmente tivemos um problema...')
except (ValueError, TypeError):
    print('Tivemos um problema com os tipos de dados que você digitou')
except ZeroDivisionError:
    print('Não é possível dividir um número por \"0\" ')
except KeyboardInterrupt:
    print(f'O Usuário preferiu não informar os dados!')

else:   
    print(f'O Resultado é {r:.1f}')
finally:
    print('Volte sempre!')
