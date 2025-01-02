def verificar_palindromo():
    frase = input('Digite a frase: ').strip().lower()
    frase_limpa = ''.join(char for char in frase if char.isalnum())  # Remove espaços e caracteres especiais
    frase_invertida = frase_limpa[::-1]

    if frase_limpa == frase_invertida:
        print('É um palíndromo!')
    else:
        print('Não é um palíndromo.')

# Chamando a função
verificar_palindromo()
