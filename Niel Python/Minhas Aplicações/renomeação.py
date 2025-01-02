import os
from datetime import datetime

def renomear_fotos(diretorio, numero_inicial):
    try:
        # Obtém todos os arquivos no diretório
        arquivos = [arquivo for arquivo in os.listdir(diretorio) if os.path.isfile(os.path.join(diretorio, arquivo))]
        
        # Ordena os arquivos pela data de modificação
        arquivos.sort(key=lambda arquivo: os.path.getmtime(os.path.join(diretorio, arquivo)))
        
        # Renomeia os arquivos com a numeração definida
        for i, arquivo in enumerate(arquivos, start=numero_inicial):
            extensao = os.path.splitext(arquivo)[1]  # Pega a extensão do arquivo
            novo_nome = f"{i}{extensao}"  # Define o novo nome
            caminho_antigo = os.path.join(diretorio, arquivo)
            caminho_novo = os.path.join(diretorio, novo_nome)
            
            # Renomeia o arquivo
            os.rename(caminho_antigo, caminho_novo)
            print(f"{arquivo} -> {novo_nome}")
            
        print("\nRenomeação concluída!")
    except Exception as e:
        print(f"Erro: {e}")

# Diretório já configurado
diretorio = r"C:\Users\NielS2\Desktop\Atividades_Python"
numero_inicial = int(input("Digite o número inicial para a renumeração: "))
renomear_fotos(diretorio, numero_inicial)
