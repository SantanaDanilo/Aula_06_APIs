import requests

try:
    resposta = requests.get("https://dominio-que-nao-existe-12345.com", timeout=5)
    resposta.raise_for_status()

    dados = resposta.json()

    print(dados["title"])

except requests.exceptions.Timeout:
    print("A API demorou demais!")

except requests.exceptions.ConnectionError:
    print("Erro de conexão!")

except requests.exceptions.HTTPError:
    print(resposta.status_code)
    print("Erro HTTP!")

else:
    print("Tudo ocorreu bem!")