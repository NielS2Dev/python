from ex_115.lib.interface import *
def arquivoExiste(nome):
    try:
        a = open(nome, 'rt') # ler arquivo de texto r de ler em ingles e t de teste
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True
    
    
def criararquivo(nome):
    try:
        a = open(nome, 'wt+') # w de escrever em ingles e t de teste e o + e pra criar
        # esse + que faz a mágica de criar o arquivo 
        a.close()
    except:
        print('Houve um erro na criação do arquivo')
    else:
        print(f'Arquivo {nome} criado com sucesso!')
    

def lerArquivo(nome):
    try:
        a = open(nome, 'rt') # r é ler = read
    except:
        print('Erro ao ler o Arquivo')
    else:
        cabeçalho('PESSOAS CADASTRADAS')
        for linha in a:
            dado = linha.split(';')
            dado[1] = dado[1].replace('\n', '')
            print(f'{dado[0]:<30}{dado[1]:>3} anos')
    finally:
        a.close()
    

def cadastrar(arq, nome = 'Desconhecido' , idade = 0):
    try:
        a = open(arq, 'at') # a - apend 
    except:
        print('Houve um erro na arbertura do arquivo')
    else:
        try:
            a.write(f' {nome}; {idade}\n') # w= write é escrever
        except:
            print('Houve um erro na hora de escrever os dados')
        else:
            print(f'Novo registro de {nome} adicionado')
            a.close()
             