def binario (valor):
    binario = []
    novo_valor = valor
    while novo_valor > 0:
        binario.append(novo_valor % 2)
        novo_valor = novo_valor // 2
    binario.reverse()
    return binario

def octal (valor):
    octal = []
    novo_octal = valor
    while novo_octal > 0:
        octal.append(novo_octal % 8)
        novo_octal = novo_octal // 8
    octal.reverse()
    return octal


numero = int(input('Digite um número:   '))
print(f'O Resultado do binário é {binario(numero)}')
print(f'O Resultado do octal é {octal(numero)}')
hexadecimal = hex(numero)[2:] # Fatiar, pois a função "HEX" do python inicia com 0x
print(f'O Resultado para Hexadecimal é {hexadecimal}')










