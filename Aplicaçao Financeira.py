'''
Aplicação Financeira
Desenvolva um algoritmo que receba o valor 
de um depósito em poupança, calcule e mostre o
valor após um mês de aplicação na poupança, 
sabendo que a poupança rende 5% ao mês.
'''
deposito = float(input("Informe o valor a ser depositado:"))
v_ajust = deposito
i = 1 <=12  
v_ajust += (v_ajust*0.05)
print("O valor do deposito de RS", deposito)
print("O valor reajustado com 5% ao mes em um ano")
print("RS", v_ajust)
