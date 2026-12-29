import requests

parametros = {
    "userId": 1
}

resposta = requests.get("https://jsonplaceholder.typicode.com/posts", params=parametros)

try:
    print(resposta.status_code)
    resposta.raise_for_status()
    dados = resposta.json()

    print(len(dados))

    for item in dados:
        print(f"ID: {item["id"]} | Título: {item["title"]}")

except requests.exceptions.HTTPError:
    print("Erro na requisição!")

novo_post = {
    "title": "Meu primeiro post",
    "body": "Aprendendo a enviar dados com Python",
    "userId": 1
}

envio = requests.post("https://jsonplaceholder.typicode.com/posts", json=novo_post)
print(envio.status_code)

resposta_post = envio.json()

print(resposta_post)

alteracao = {
    "title": "Título atualizado com PATCH"
}

alteracao_patch = requests.patch("https://jsonplaceholder.typicode.com/posts/1", json=alteracao)

print(alteracao_patch.status_code)

alteracao_post = alteracao_patch.json()
print(alteracao_post)

post_atualizado = {
    "userId": 1,
    "title": "Título substituído com PUT",
    "body": "Contrúdo completo enviado com PUT"
}

alteracao_put = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=post_atualizado)
print(alteracao_put.status_code)

put_post = alteracao_put.json()
print(put_post)

exclusao = requests.delete("https://jsonplaceholder.typicode.com/posts/1")

try:
    print(exclusao.status_code)
    exclusao.raise_for_status()

except requests.exceptions.HTTPError:
    print("Erro na requisição!")

# Testando o fluxo de versionamento do Git