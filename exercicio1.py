""" faça um programa que leia o nome e o sexo de 10 pessoas. ao final informar a
quantidade de homens e mulheres
"""

#inicializa os contadores

homens = 0
mulheres = 0

# laço para ler os dados de 10 pessoas

for i in range(1, 11):
    print(f"\nPessoa {i}")
    nome = input("Digite o nome: ")
    sexo = input("Digite o sexo (M/F): ").strip().upper()

    #verifica e atualiza os contadores

    if sexo == 'M':
        homens += 1
    elif sexo == 'F':
        mulheres += 1
    else:
        print("Sexo inválido! Por favor, use apenas M ou F.")

# Exibe o resultado

print("\nResumo:")
print(f"Total de homens: {homens}")
print(f"Total d mulheres: {mulheres}")