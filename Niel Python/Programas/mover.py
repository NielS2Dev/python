import os
import shutil

# Diretórios de origem e destino
source_dir = r'C:\Users\Niel\Videos\kerolaychaves'
destination_dir = r'C:\Users\Niel\Videos\kerolaychaves2'

# Função para mover arquivos
def move_files(src, dst):
    # Verifica se o diretório de destino existe, se não, cria-o
    if not os.path.exists(dst):
        os.makedirs(dst)

    # Percorre todos os diretórios e arquivos no diretório de origem
    for root, dirs, files in os.walk(src):
        for file in files:
            # Cria o caminho completo do arquivo
            file_path = os.path.join(root, file)
            # Move o arquivo para o diretório de destino
            shutil.move(file_path, os.path.join(dst, file))

# Chama a função para mover os arquivos
move_files(source_dir, destination_dir)
