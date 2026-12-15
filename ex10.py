# Programa de gestão de notas de uma turma
# ATENÇÃO: este programa NÃO tem nenhum tratamento de erros (de propósito!)

alunos = ["Ana", "Pedro", "João", "Marta"]
notas = [15, 12, 18, 9]

print("=== Gestão de Notas ===")
print("Alunos:", alunos)

# 1) Escolher um aluno pela posição
posicao = int(input("Posição do aluno (0 a 3): "))
print("Aluno escolhido:", alunos[posicao], "- nota:", notas[posicao])

# 2) Calcular a média de um grupo de alunos
total_pontos = int(input("Soma das notas do grupo: "))
numero_alunos = int(input("Quantos alunos tem o grupo? "))
media = total_pontos / numero_alunos
print("Média do grupo:", media)

# 3) Ler as observações de um aluno a partir de um ficheiro
nome_ficheiro = input("Nome do ficheiro com as observações: ")
ficheiro = open(nome_ficheiro, "r")
print(ficheiro.read())
ficheiro.close()

# 4) Ver a nota de uma disciplina
disciplinas = {"PSI": 16, "Matemática": 13, "Português": 14}
disciplina = input("Disciplina (PSI, Matemática ou Português): ")
print("Nota a", disciplina, ":", disciplinas[disciplina])

print("Programa terminado.")
