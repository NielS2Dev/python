import requests

def converter_real_para_dolar(valor_em_reais):
    try:
        # URL da API de taxa de câmbio
        url = "https://api.exchangerate-api.com/v4/latest/BRL"
        
        # Fazendo a solicitação
        response = requests.get(url)
        dados = response.json()
        
        # Obtendo a taxa de câmbio BRL para USD
        taxa_usd = dados['rates']['USD']
        
        # Convertendo o valor
        valor_em_dolares = valor_em_reais * taxa_usd
        return valor_em_dolares
    except Exception as e:
        print(f"Erro ao obter a taxa de câmbio: {e}")
        return None

