import urllib.request
from urllib.error import URLError, HTTPError

def verificar_site(url):
    try:
        # Tentando abrir o site
        resposta = urllib.request.urlopen(url)
        # Se a resposta for recebida com sucesso, o site está 'on'
        print(f"O site {url} está ON! Status code: {resposta.status}")
    except HTTPError as e:
        # Caso o servidor retorne um erro HTTP, exibe o código do erro
        print(f"O site {url} está fora do ar! Código de erro HTTP: {e.code}")
    except URLError as e:
        # Caso o site não seja alcançado (exemplo: DNS não encontrado)
        print(f"O site {url} não pôde ser acessado. Erro: {e.reason}")
    except Exception as e:
        # Captura outros erros inesperados
        print(f"Ocorreu um erro ao tentar acessar {url}: {e}")

# Exemplo de uso
url = "https://www.google.com"
verificar_site(url)

url_invalido = "https://www.exemplo-invalido.com"
verificar_site(url_invalido)
