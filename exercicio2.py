# Passo 1: Perguntar a quantidade de alunos
quantidade_alunos = int(input("Quantos alunos tem na turma? "))

# Variável para somar todas as médias individuais
soma_das_medias = 0

# Passo 2: Loop para cada aluno
for i in range(quantidade_alunos):
    print(f"\nAluno {i + 1}")

    nome = input("Nome do aluno: ")

    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))

    media = (nota1 + nota2) / 2
    soma_das_medias += media  # Acumulando para média da turma

    print(f"Média de {nome}: {media:.2f}")

    if media >= 7.0:
        print("Situação: Aprovado ✅")
    else:
        print("Situação: Reprovado ❌")

# Passo 3: Calcular a média da turma
media_turma = soma_das_medias / quantidade_alunos
print(f"\nMédia da turma: {media_turma:.2f}")