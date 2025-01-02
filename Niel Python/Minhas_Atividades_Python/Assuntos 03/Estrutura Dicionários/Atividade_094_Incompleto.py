galera = list()
while True:
    pessoa = dict()  # Cria um novo dicionário para cada pessoa
    pessoa['nome'] = str(input('Nome:   '))
    
    while True:
        pessoa['sexo'] = str(input('Sexo [M/F]: ')).upper()[0]
        if pessoa['sexo'] in 'MF':
            break
        print(f'ERRO!! Por favor, digite apenas M ou F')
    
    pessoa['idade'] = int(input('Idade: '))  # Agora a idade é pedida fora do loop do sexo
    
    galera.append(pessoa.copy())  # Adiciona a pessoa à lista galera
    
    while True:
        resp = str(input('Quer continuar [S/N]: ')).upper()
        if resp in 'SN':
            break
        print('ERRO! Responda apenas S ou N')
    
    if resp == 'N':
        break  # Sai do loop principal se a resposta for 'N'

print(galera)
