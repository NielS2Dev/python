lanche = ('Hambuguer', 'água', 'doce', 'bolo')

for c in range(0, len(lanche)):
    print(f'O Lanche de número {c} é o lanche {lanche[c]}')

# ou são iguais
for pos, comida in enumerate(lanche):
    print(f'A comida {comida} está na posição {pos}')

# ou é diferente

for comida in lanche:
    print(f'Vou comer {comida}')



