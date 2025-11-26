'''
Milhares Centenas Dezenas Unidades
Elabore um algoritmo que decomponha o número 1738, 
informando ao usuário o número de unidades, dezenas, 
centenas e milhares.
'''
x = 1738
m = (x - x%1000)/1000
c = x%1000
c = (c - 100)/100
d = x%100
d = (d - d%10)/10
u = x%10
print("milhar:", m)
print("Centanas:", c)
print("Dezenas:", d)
print("Unidades:", u)
