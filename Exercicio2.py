# Entrada do nível do professor
nivel = int(input("Digite o nível do professor (1 ou 2): "))

# Verificação do nível
if nivel != 1 and nivel != 2:
    print("Nível inválido! Digite 1 ou 2.")
else:
    # Entrada da quantidade de horas/aula no mês
    horas = float(input("Digite a quantidade de horas/aula dadas no mês: "))

    # Definição do valor da hora/aula conforme o nível
    if nivel == 1:
        valor_hora = 56.00
    else:
        valor_hora = 66.00

    # Cálculo do salário base
    salario_base = horas * valor_hora

    # Cálculo do DSR (15% do salário base)
    dsr = salario_base * 0.15

    # Cálculo do salário total
    salario_total = salario_base + dsr

    # Exibição do resultado
    print(f"Salário total do professor: R${salario_total:.2f}")