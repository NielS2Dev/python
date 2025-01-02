pessoas = {'nome': 'Antoniel', 'sexo': 'M', 'idade': 23}

for k in pessoas.keys():
    print(k)

print()

for v in pessoas.values():
    print(v)

print()

for k, v in pessoas.items():
    print(f'{k} = {v}')