'''
Conversão Kilos em Dias
Desenvolva um algoritmo que receba uma 
quantidade de um alimento em quilos, calcule e 
mostre quantos dias durará esse alimento 
para uma pessoa que consome 50 gramas desse alimento por
dia.
'''
peso = float(input("Informe o peso (Kg) do alimento:"))
gramas = peso*1000
dias = gramas/50
print("A quantidade de dias:", dias)
