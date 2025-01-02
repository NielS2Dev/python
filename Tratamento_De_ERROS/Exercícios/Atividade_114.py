import urllib.request

def verificar_site(url):
    try:
        # Tenta fazer a requisição ao site
        resposta = urllib.request.urlopen(url)
        # print(f"O site {url} está ON!") # vou por dentro de um else
    except:
        # Se qualquer erro ocorrer, considera que o site está OFF
        print(f"\033[31mO site {url} está OFF!\033[m")
    else:
        print(f"\033[32mO site {url} está ON!\033[m")

# Exemplo de uso
url = "https://www.google.com"
verificar_site(url)
