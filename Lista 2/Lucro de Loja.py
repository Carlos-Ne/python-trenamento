'''
Lucro de Loja

Uma loja vende bicicletas com um acréscimo de 50% sobre o 
seu preço de custo. Ela paga a cada vendedor dois salários-mínimos 
mensais, mais uma comissão de 15% sobre o preço de custo de
cada bicicleta vendida, dividida igualmente entre eles. Escreva 
um algoritmo que leia o número de empregados da loja, o valor do 
salário-mínimo, o preço de custo de cada bicicleta, o número de
bicicletas vendidas, calcule e escreva: O salário final de cada 
empregado e o lucro (liquido) da loja.
'''
n_emp_loja = float(input("Informe o numero de funcionarios da loja:"))
salario_min = float(input("Informe o salario nimimo:"))
p_cust_bic = float(input("Informe o gusto das blicicletas:"))
n_bic_vendida = float(input("Informe o numero de bicicletas vendidas:"))
v_total_bic_vendida = (p_cust_bic + (p_cust_bic * 0.5)) * n_bic_vendida
comissao = p_cust_bic * 0.15 * n_bic_vendida
salario_final = 2 * salario_min + comissao/n_emp_loja
lucro_liq = v_total_bic_vendida - (salario_final * n_emp_loja)
print("O salario final de cada funcionario é RS:", salario_final)
print("O lucro liquido da loja é:", lucro_liq)
