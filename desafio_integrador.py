import requests

url = "https://dummyjson.com/products"

try:
    produtos = requests.get(url, timeout=5)
    produtos.raise_for_status()

    dados = produtos.json()

    lista_produtos = dados["products"]

    encontrados = []

    while True:
        try:
            preco_maximo = float(input("Qual o preço máximo? "))

            if preco_maximo > 0:
                break
            
        except ValueError:
            print("Digite um preço válido!")

    for item in lista_produtos:
        if item["price"] <= preco_maximo:
            encontrados.append(item)

    if not encontrados:
        print("Nenhum produto encontrado!")

    else:
        for produto in encontrados:
            print(f"Nome: {produto["title"]} | Preço: R$ {produto["price"]:.2f}")

    print(f"Total de produtos encontrados: {len(encontrados)}")

except requests.exceptions.Timeout:
    print("A API demorou demais!")

except requests.exceptions.ConnectionError:
    print("Erro de conexão!")

except requests.exceptions.HTTPError:
    print(produtos.status_code)
    print("Erro HTTP!")