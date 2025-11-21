import requests
#começar criando uma função pra recuperar os dados de uma determinada moeda:
def get_cotacao(destino = 'BRL'):

    url = 'https://api.exchangerate-api.com/v4/latest/' + destino

    response = requests.get(url)

    data = response.json()

    if response.status_code == 200:

        return data["rates"]

    else:
        print("Erro ao recuperar os dados: ", response.status_code)
        return None

def converter_cotacao(origem = 'USD', destino = 'BRL', valor = 1):
    rates = get_cotacao(destino)
    return round(valor / rates[origem], 4)