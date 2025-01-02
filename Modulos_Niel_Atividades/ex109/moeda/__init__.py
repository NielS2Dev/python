def aumentar(v, p = 0, formato = False):
    res = v + (v * p / 100) 
    if formato == False:
        return res
    else:
        return moeda(res)



def diminuir(v, p = 0, formato = False):
    res = v - (v  * p / 100)
    return res if formato is False else moeda(res)   

        
def dobro(n = 0, formato = False):
    res = n * 2
    return res if not formato else moeda(res)
    

def metade(n = 0, formato = False):
    res = n / 2
    return res if not formato else moeda(res)


def moeda(preço, moeda = 'R$', formato = False):
    return f'{moeda}{preço:.2f}'.replace('.', ',')


def resumo(x):
    f = 'RESUMO DO VALOR'
    print('-' * 40)
    print(f'{f}')
    print('-' * 40)
