def calculo (x):
    for c in range (0, 11):
        resultado = (x * c)
        num = int(x)
        print(f'{num} x {c} == {resultado:.0f}')

while True:
    tabuada = float(input('Digite o número para o calculo da tabuada: '))
    if tabuada < 0:
        break
    calculo(tabuada)
print('Programa encerrado! ')
