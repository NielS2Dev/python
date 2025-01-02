from ex109 import moeda

p = float(input('Digite o preço:    '))

print(f'A Metade de {moeda.moeda(p)} é {moeda.metade(p)}')
print(f'O Dobro de {moeda.moeda(p)} é {moeda.dobro(p)}')
print(f'Aumentando 10%, temos {moeda.aumentar(p, 10)}')
print(f'Reduzindo 13%, temos {moeda.diminuir(p, 13)}')



