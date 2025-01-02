from random import randint
from operator import itemgetter # new foundation

jogo = {'jogador1': randint(1, 6),
        'jogador2' : randint(1, 6),
        'jogador3' : randint(1, 6),
        'jogador4' : randint(1, 6),
        'jogador5' : randint(1, 6,)
        }
raking = dict()

for k, v in jogo.items():
    print(f'O {k} sorteou o número {v}')

raking = sorted(jogo.items(), key=itemgetter(1), reverse = True) # This function is used to import ir order of value

print(raking)   