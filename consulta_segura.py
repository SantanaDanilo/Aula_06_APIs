import requests

try:
    resposta = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=5)
    resposta.raise_for_status()

    posts = resposta.json()

    for post in posts:
        if post["userId"] == 2:
            print(f"Título: {post["title"]}")

except requests.exceptions.Timeout:
    print("Tempo de conexão excedido!")

except requests.exceptions.ConnectionError:
    print("Erro de conexão!")

except requests.exceptions.HTTPError:
    print(f"Erro HTTP, Status: {resposta.status_code}")

else:
    print("Tudo ocorreu bem :)")