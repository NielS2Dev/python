maiores_de_18 = homens = menores_de_20 = 0
while True:
    idade = int(input('Idade:   '))
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input('Sexo [M/F]:   ')).upper()
        if sexo == 'M':
            homens += 1
    if idade >= 18:
        maiores_de_18 += 1
    if sexo == 'M' and idade <= 20:
        menores_de_20 += 1
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Quer continuar [S/N]:    ')).upper()
    if continuar == 'N':
        break
print(f'''Total de pessoas com 18 anos é de {maiores_de_18}
Ao todo temos {homens} homens cadastrados
e temos {menores_de_20} mulheres com menos de 20 anos''')

