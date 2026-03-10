import os 

os.system("cls")

nome = (input("Digite seu nome: "))
sexo = (input("Digite seu sexo: "))
estado_civil = (input("Digite estado civil da pessoa: "))

tempo_casada = ""
 
if sexo == "Feminino" and estado_civil == "Casada": 
    tempo_casada = input("Digite o tempo de casada: ")

print(f" {nome}")
print(f"Sexo: {sexo}")
print(f"Estado Civil: {estado_civil}")

if tempo_casada != "":
    print(f"Tempo de casada: {tempo_casada}")