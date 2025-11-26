'''
Porcentagem e Condição
A turma C e composta de 60 alunos, e a turma D de 20 alunos. 
Escreva um algoritmo que leia o percentual de alunos 
reprovados na turma C, o percentual de aprovados na turma D, 
calcule e escreva:
a) O número de alunos reprovados na turma C.
b) O número de alunos reprovados na turma D.
c) A percentagem de alunos reprovados em relação ao total de alunos das duas turmas.
'''
pRepTC = float(input("Informe percentual de REPROVADOS na turma C:"))
pAprTD = float(input("Informe percentual de APROVADOS na turma D:"))
repC = (pRepTC / 100)*60
repD = ((100-pAprTD)/100)*20
Total_Rep = repC+repD
Talunos = 60 + 20
percT_rep = (Total_Rep*100)/Talunos
print("O numero de alunos reprovados na turma C:", repC)
print("O numero de alunos reprovados na turma D:", repD)
print("A percentagem de alunos reprovados em relaçao ao total")
print("de alunos das duas turmas:", percT_rep,"%")
