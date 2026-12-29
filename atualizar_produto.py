import requests

url = "https://dummyjson.com/products/1"

produto = {
    "price": 799.99
}

resposta = requests.patch(url,json=produto)

print(resposta.status_code)
print(resposta.json())