# Conversos de moedas.
import requests # Importando a biblioteca 

def converter_real_para_dolar(valor_em_reais): # Criando a função para converter.
    try: 
        url = "https://api.exchangerate-api.com/v4/latest/BRL" # URL DE API Para obter a taxa de câmbio


        response = requests.get(url) 
        # Fazendo a requesição // O método requests.get() envia uma solicitação HTTP para a URL da API.
        # Ele retorna uma resposta, que é armazenada na variável response


        dados = response.json()
        # O método .json() converte o conteúdo da resposta da API em um dicionário Python.
        # O dicionário contém informações como as taxas de câmbio.


   
        taxa_usd = dados['rates']['USD']
        # Obtendo a Taxa de Câmbio BRL → USD
        # Aqui, o código acessa a chave 'rates' no dicionário retornado e, 
        # dentro dela, obtém o valor associado à chave 'USD'

        valor_em_dolares = valor_em_reais * taxa_usd # Multiplicand o reais por dolar
        return valor_em_dolares
    except Exception as e:
        print(f"Erro ao obter a taxa de câmbio: {e}")
    return None

    # Exemplo de uso
valor_reais = 100  # Valor em reais a ser convertido
valor_dolares = converter_real_para_dolar(valor_reais)

if valor_dolares:
    print(f"R$ {valor_reais:.2f} equivale a $ {valor_dolares:.2f}")
else:
    print("Não foi possível realizar a conversão.")
