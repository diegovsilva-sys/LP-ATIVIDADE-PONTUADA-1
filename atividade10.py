import os

os.system("cls")

     
PRECO_ALCOOL = 3.79
PRECO_GASOLINA = 6.59

litros = float(input("Digite a quantidade de litros vendidos: "))
tipo = input("Digite o tipo de combustível (A - Álcool, G - Gasolina): ").strip().upper()
print("Por favor, insira um número válido para a quantidade de litros.")

if tipo == 'A':
        nome_combustivel = "Álcool"
        if litros <= 25:
            desconto = 0.02 
        else:
            desconto = 0.04 
            
        valor_bruto = litros * PRECO_ALCOOL
        valor_final = valor_bruto - (valor_bruto * desconto)

elif tipo == 'G':
        nome_combustivel = "Gasolina"
        if litros <= 25:
            desconto = 0.03
        else:
            desconto = 0.05 
            
        valor_bruto = litros * PRECO_GASOLINA
        valor_final = valor_bruto - (valor_bruto * desconto)

else:
        print("Tipo de combustível inválido! Use apenas 'A' ou 'G'.")

print("\n--- Cupom Fiscal ---")
print(f"Combustível: {nome_combustivel}")
print(f"Quantidade: {litros:.2f} litros")
print(f"Desconto aplicado: {desconto * 100:.0f}%")
print(f"Valor a pagar: R$ {valor_final:.2f}")
print("--------------------")
