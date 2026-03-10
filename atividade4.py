import os

os.system("cls")

# Lê a quantidade adquirida em Kg
kg_morango = float(input("Quantidade de morangos (em Kg): "))
kg_maca = float(input("Quantidade de maçãs (em Kg): "))

# Calculando  morangos
if kg_morango <= 5:
    valor_morango = kg_morango * 2.50
else:
    valor_morango = kg_morango * 2.20

# Calculando maçãs
if kg_maca <= 5:
    valor_maca = kg_maca * 1.80
else:
    valor_maca = kg_maca * 1.50

# Calcula os totais (peso e valor)
total_kg = kg_morango + kg_maca
valor_total = valor_morango + valor_maca

# Aplica o desconto de 10% se atingir as condições
if total_kg >= 10 or valor_total > 15.00:
    desconto = valor_total * 0.10
    valor_total = valor_total - desconto
    print(f"\nDesconto de 10% aplicado! (R$ {desconto:.2f})")

# Mostra o valor final formatado com duas casas decimais
print(f"Valor total a ser pago: R$ {valor_total:.2f}")