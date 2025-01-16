import os
import shutil

def copiar_videos(origem, destino, extensoes):
    """
    Copia todos os arquivos com as extensões especificadas de uma pasta (e subpastas) para outra.

    :param origem: Caminho da pasta de origem.
    :param destino: Caminho da pasta de destino.
    :param extensoes: Lista de extensões de arquivos para copiar.
    """
    if not os.path.exists(destino):
        os.makedirs(destino)

    for root, _, files in os.walk(origem):
        for file in files:
            if any(file.lower().endswith(ext) for ext in extensoes):
                caminho_origem = os.path.join(root, file)
                caminho_destino = os.path.join(destino, file)

                # Adiciona um número ao nome do arquivo, caso ele já exista na pasta de destino
                contador = 1
                while os.path.exists(caminho_destino):
                    nome, extensao = os.path.splitext(file)
                    caminho_destino = os.path.join(destino, f"{nome}_{contador}{extensao}")
                    contador += 1

                shutil.copy2(caminho_origem, caminho_destino)
                print(f"Arquivo copiado: {caminho_origem} -> {caminho_destino}")

if __name__ == "__main__":
    pasta_origem = input("E:\kerolaychaves").strip()
    pasta_destino = input("E:\kerolaychaves2").strip()

    # Extensões de vídeo que queremos copiar
    extensoes_videos = [".mp4", ".mkv", ".ts"]

    copiar_videos(pasta_origem, pasta_destino, extensoes_videos)
    print("\nProcesso concluído!")