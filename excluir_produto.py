import requests

url = "https://dummyjson.com/products/1"

resposta = requests.delete(url)

print(resposta.status_code)
print(resposta.json())