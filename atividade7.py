import os

os.system("cls")

nome_produto = input("Descrição do produto: ")
quantidade = int(input("Quantidade: "))
preco_unitario = float(input("Preço unitário: "))

total_bruto = quantidade * preco_unitario

if quantidade <= 5:
    desconto = total_bruto * 0.02
elif quantidade <= 10 :
    desconto = total_bruto * 0.03
else:
    desconto = total_bruto * 0.05

valor_desconto = total_bruto * desconto
total_a_pagar = total_bruto - valor_desconto

print("-" * 30)
print(f"Produto: {nome_produto}")
print(f"Total bruto: R$ {total_bruto:.2f}")
print(f"Desconto: R$ {valor_desconto:.2f}")
print(f"Total a pagar: R$ {total_a_pagar:.2f}")