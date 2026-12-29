import requests

url = "https://dummyjson.com/products/add"

produto = {
    "nome": "Monitor Gamer",
    "preco": 899.99,
    "categoria": "eletronics"
}

envio = requests.post(url, json=produto)

print(envio.status_code)
print(envio.json())