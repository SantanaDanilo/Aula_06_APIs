import requests

try:
    dummy = requests.get("https://dummyjson.com/products")
    dummy.raise_for_status()

    produtos = dummy.json()
    encontrados = []

    for produto in produtos["products"]:
        if produto["price"] < 100:
            encontrados.append(produto)
        
    if not encontrados:
        print("Nenhum produto encontrado!")

    else:
        for item in encontrados:
            print(f"Nome: {item["title"]} - Preço: R$ {item["price"]:.2f}")

        print(f"Produtos encontrados: {len(encontrados)}")

except requests.exceptions.Timeout:
    print("Tempo de conexão excedido!")

except requests.exceptions.ConnectionError:
    print("Erro de conexão!")

except requests.exceptions.HTTPError:
    print(f"Erro HTTP, Status: {dummy.status_code}")