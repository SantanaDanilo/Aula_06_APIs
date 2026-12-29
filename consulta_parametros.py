import requests

parametros = {
    "userId": 2,
    "_limit": 5
}

resposta = requests.get("https://jsonplaceholder.typicode.com/posts", params=parametros)
dados = resposta.json()

for item in dados:
    print(f"ID: {item["id"]} | Título: {item["title"]}")

print(f"Posts recebidos: {len(dados)}")