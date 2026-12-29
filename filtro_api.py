import requests

paramentros = {
    "userId": 2
}

resposta = requests.get("https://jsonplaceholder.typicode.com/posts", params=paramentros)

produtos = resposta.json()

encontrados = []

for produto in produtos:
    if "est" in produto["title"]:
        encontrados.append(produto)

for item in encontrados:
    print(f"User ID: {item["userId"]} | ID: {item["id"]} | Título: {item["title"]} | Corpo: {item["body"]}")

print(f"Total de produtos encontrados: {len(encontrados)}")