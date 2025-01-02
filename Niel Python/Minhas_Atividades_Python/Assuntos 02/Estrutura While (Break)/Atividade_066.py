contador = 0
soma = 0
while True:
    leia_numeros = int(input('Digite um número [999 para parar, caso queira]:   '))
    if leia_numeros == 999:
        break
    contador += 1
    soma += leia_numeros
print(f'Programa finalizado, o nosso sistema registrou {contador}x cadastros em que somados resultam em {soma}')

