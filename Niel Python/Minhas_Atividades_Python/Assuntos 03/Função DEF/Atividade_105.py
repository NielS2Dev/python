def notas(* n, sit = False):
    """

Este código define uma função chamada notas que recebe uma lista de notas e calcula o total de notas,
a maior, a menor e a média delas. Se o parâmetro sit for definido como True, ele também informa a situação do 
aluno com base na média: "BOA" (média >= 7), "RAZOÁVEL" (média >= 5) ou "RUIM" (média < 5). 
A função retorna essas informações em um dicionário.
    
    """
    
    r = dict()
    r['total'] = len(n)
    r['maior'] = max(n)
    r['menor'] = min(n)
    r['media'] = sum(n)/len(n)
    if sit:
       if r['media'] >= 7:
           r['situação'] = 'BOA'
       elif r['media'] >= 5:
           r['situação'] = 'RAZOÁVEL'
       else:
           r['situação'] = 'RUIM'


    return r

resp = notas(4, sit= True)
print(resp)
help(notas)