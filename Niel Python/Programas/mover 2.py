import os
import shutil

# Diretórios de origem e destino
source_dir = r'C:\Users\Niel\Videos\kerolaychaves'  # Substitua pelo diretório de origem
destination_dir = r'C:\Users\Niel\Videos\kerolaychaves2'  # Substitua pelo diretório de destino

# Extensões de vídeo desejadas
video_extensions = {'.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv'}

# Função para mover arquivos de vídeo
def move_video_files(src, dst)
    # Verifica se o diretório de destino existe, se não, cria-o
    if not os.path.exists(dst)
        os.makedirs(dst)

    # Percorre todos os diretórios e arquivos no diretório de origem
    for root, _, files in os.walk(src)
        for file in files
            # Verifica se o arquivo tem uma extensão de vídeo
            if os.path.splitext(file)[1].lower() in video_extensions
                # Cria o caminho completo do arquivo
                file_path = os.path.join(root, file)
                # Move o arquivo para o diretório de destino
                shutil.move(file_path, os.path.join(dst, file))

# Chama a função para mover os arquivos de vídeo
move_video_files(source_dir, destination_dir)
