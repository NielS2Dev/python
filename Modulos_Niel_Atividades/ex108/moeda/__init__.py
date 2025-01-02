def aumentar(v, p = 0):
    porcentagem = (100 + p) / 100
    return v * porcentagem
    
def diminuir(v, p = 0):
    porcentagem = (100 - p) / 100
    return v * porcentagem    
        
def dobro(n = 0):
    return n * 2
            
            
def metade(n = 0):
    return n / 2


def moeda(preço, moeda = 'R$'):
    return f'{moeda}{preço:.2f}'.replace('.', ',')

                