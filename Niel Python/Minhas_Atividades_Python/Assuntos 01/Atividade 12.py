import time

print('Vamos calcular quanto ficará o preço do seu produto com o nosso cumpom de desconto de 5%')

valor = int(input('Por gentileza digite o valor do seu produto: '))

novo_valor  = valor * 0.95

valor_str = str(novo_valor)
valor_final = valor_str.replace(".", ",")

print(f'O Novo valor do produto é R$: {valor_final}')
