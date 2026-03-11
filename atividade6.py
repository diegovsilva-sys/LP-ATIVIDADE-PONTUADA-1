import os

os.system("cls")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

# Calculando media
media = (nota1 + nota2) / 2

# Exibe o valor da média
print(f"\nMédia do aluno: {media:.1f}")

# Verificando 
if media >= 6.0:
    print("Situação: Aprovado! Parabéns pelo seu desempenho!")
elif media >= 4.0:
   
    print("Situação: Em recuperação.")
else:
    print("Situação: Reprovado.")