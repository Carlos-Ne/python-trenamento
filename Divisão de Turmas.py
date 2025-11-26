'''
Divisão de Turmas
Uma escola deseja dividir os alunos de uma série em três turmas. 
Entretanto, deverá ocorrer um equilíbrio no número de alunos em 
cada turma. Caso ocorra diferença no número de alunos, esta
deverá ser a mínima. Escreva um algoritmo que leia o número de 
alunos da série, calcule e mostre o número de alunos em cada turma.
'''
n_alunos = float(input("Informe o numero de alunos:"))
turma_A = n_alunos /3
turma_B = n_alunos /2
turma_C = n_alunos
n_alunos -= turma_A
n_alunos -= turma_B

print("O numero de alunos na turma A é:", turma_A)
print("O numero de alunos na turma B é:", turma_B)
print("O numero de alunos na turma C é:", turma_C)
