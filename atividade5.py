import os
os.system("cls")

# Lê o código da operação
operacao = input("Digite a operação desejada (+, -, * ou /): ")

# Lê os valores inteiros de A e B
A = int(input("Digite o valor de A: "))
B = int(input("Digite o valor de B: "))

# Verifica qual operação foi escolhida e calcula o resultado
if operacao == '+':
    resultado = A + B
elif operacao == '-':
    resultado = A - B
elif operacao == '*':
    resultado = A * B
elif operacao == '/':
    if B != 0:
        resultado = A / B
    else:
        resultado = "Erro: Divisão por zero não é permitida."
else:
    resultado = "Operação inválida."

# Exibe o resultado
if isinstance(resultado, (int, float)):
    print(f"Resultado de {A} {operacao} {B} = {resultado}")
else:
    print(resultado)