produtos = [
    {"nome": "Teclado", "preco": 120.00},
    {"nome": "Mouse", "preco": 80.00},
    {"nome": "Monitor", "preco": 900.00},
    {"nome": "Headset", "preco": 140.00},
    {"nome": "Webcam", "preco": 200.00}
]

contador = 0

for produto in produtos:
    if produto["preco"] < 150.00:
        contador += 1
        print(f"{produto["nome"]} - R$ {produto["preco"]:.2f}")

print(f"Total de produtos encontrados: {contador}")