#EXEMPLO WHILE COM CONTADOR

qth = 0
qtm = 0

contador = 0
qt = int(input("Quantas Pessoas vai Cadastrar ? "))

while contador < qt:
    nome = input("Digite Nome:")
    sexo = input("digite F para Feminino ou M para masculino : ")
    if sexo == "M":
        qth += 1
    elif sexo == "F":
        qtm += 1
    else:
        print("digite F para Feminino ou M para masculino : ")

    contador += 1

print(f"Quantidade de Homens : {qth} - Quantidade de Mulheres : {qtm}")