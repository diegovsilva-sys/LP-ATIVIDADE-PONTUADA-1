import os

os.system("cls")

cor = input("Digite a cor do CD (Verde, Azul, Amarelo, Vermelho): ").strip().lower()

print("-" * 30)

# Estrutura dos preços
if cor == "verde":
    print("Preço: R$ 10,00")
elif cor == "azul":
    print("Preço: R$ 20,00")
elif cor == "amarelo":
    print("Preço: R$ 30,00")
elif cor == "vermelho":
    print("Preço: R$ 40,00")
else:
    print("Cor inválida! Por favor, escolha uma cor da tabela.")

print("-" * 30)