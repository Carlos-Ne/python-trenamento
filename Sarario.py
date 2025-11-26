'''
Calculando Salário
Faça um algoritmo que leia o valor 
que um funcionário ganha por hora e o 
número de horas trabalhadas no mês. Calcule e 
mostre o total do seu salário no referido mês.
'''

vhora = float(input("Informe o valor da hora trabalhada:"))
nhoras = float(input("Informe a quantidade de horas trabalhadas:"))
hextras = float(input("Quantas horas extras voce trabalhou?"))
sbruto = vhora * nhoras
hextra1 = hextras + 1.5
hbruto = sbruto + hextras
desc = hbruto /8
descr = desc /9,7

print("O salario do funcionario é: RS", descr)

