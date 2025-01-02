obejeto_aquisição = str(input('O Que você pretende comprar ? '))
valor = int(input(f'Qual o valor do(a){obejeto_aquisição} em R$: '))
salário = int(input('Qual é seu sálario atual (Sem as casas decimais) em R$: '))
tempo_do_finaciamento = int(input('Qual a sua pretenção de anos para o finaciamento ? '))

trinta_porcento_do_salario = salário * 0.30

valor_por_mes = valor / (tempo_do_finaciamento * 12 )

print(
f"""\033[32mpara pagar uma {obejeto_aquisição} no valor de R${valor:.2f} em {tempo_do_finaciamento} anos\033[m
\033[32mas pretações será de aproximadamente {valor_por_mes:.2f}\033[m
Você vai terá que pagar até 30% Do seu salário para cada parcela!
30% do seu salário correponde a {trinta_porcento_do_salario}
"""
)

if valor_por_mes <= trinta_porcento_do_salario:
    print('\033[32mImprestimo CONCEDIDO\033[m')
else:
    print('\033[31mImprestimo NEGADO\033[m')

