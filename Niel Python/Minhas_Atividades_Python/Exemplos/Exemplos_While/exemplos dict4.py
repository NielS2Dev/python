estado = dict()
brasil = list()

for c in range(2):
    estado['uf'] = str(input('Unidade Federativa:   '))
    estado['sigla'] = str(input('Sigla do Estado:   '))
    brasil.append(estado.copy())

for e in brasil:
    for k, v in e.items():
        print(f'O Campo {k} tem valor {v}')
