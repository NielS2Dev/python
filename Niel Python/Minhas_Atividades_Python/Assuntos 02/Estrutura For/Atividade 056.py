total_idade = 0
maior_idade_homem = 0
nome_velho = ''

for p in range(4):
    nome = input(f'Nome do usuário {p + 1}:  ').strip()
    idade = int(input(f'Idade do usuário {p + 1}:   '))
    sexo = input(f'Sexo [M/F] do usuário {p + 1}:   ').strip().upper()

    total_idade += idade

    # Verifica se é um homem e atualiza o mais velho
    if sexo == 'M' and idade > maior_idade_homem:
        maior_idade_homem = idade
        nome_velho = nome

media_idade = total_idade / 4
print(f'\nA média de idade é {media_idade:.1f}')
if maior_idade_homem > 0:
    print(f'O homem mais velho é {nome_velho}, com {maior_idade_homem} anos.')
else:
    print('Não há homens na lista.')
