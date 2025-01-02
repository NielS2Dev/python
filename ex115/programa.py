import os
from ex_115.lib.interface import *
from ex_115.lib.arquivo import *
import time

# Ajusta o diretório de trabalho para o diretório onde o programa está salvo
os.chdir(r'C:\Users\NielS2\Documents\Python 2024 NielS2\ex115')
print(f'Diretório atual ajustado para: {os.getcwd()}')  # Mensagem de confirmação

# Nome do arquivo a ser verificado
arq = 'niel.txt'

# Verifica se o arquivo existe
if arquivoExiste(arq):
    print('Arquivo encontrado com sucesso!')
else:
    print('Arquivo não encontrado!')
    criararquivo(arq)

# Menu principal do programa
while True:
    resposta = menu(['Ver Pessoas cadastradas', 'Cadastrar Novas pessoas', 'Sair do Sistema'])
    if resposta == 1:
        # opção de listar o conteúdo de um arquivo!
        lerArquivo(arq)
    elif resposta == 2:
        cabeçalho('NOVO CADASTRO')
        nome = str(input('Nome: '))
        idade = leiaint('Idade: ' )
        cadastrar(arq, nome, idade)
    elif resposta == 3:
        cabeçalho('Saindo do sistema... Até logo')
        break
    else:
        print('\033[31mERRO! Digite uma opção válida!\033[m')
    time.sleep(2)
