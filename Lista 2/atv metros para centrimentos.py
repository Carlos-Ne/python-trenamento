
while True:
    nome = input("Informe seu nome:")
    if (len(nome)<=3):
        print("Valor inválido")
    else:
        break
#--------------------------------------------
while True:
    idade = int(input("Informe a idade:"))
    if (idade<=0 or idade>150):
        print("Valor inválido")
    else:
        break
#--------------------------------------------
while True:
    salário = int(input("Informe o seu salário:"))
    if (salário<=0):
        print("Valor inválido")
    else:
        break
#--------------------------------------------
while True:
    sexo = input("Informe o seu sexo:")
    if (sexo in "fm"):
        break
    else:
        print("Erro de sexo")

#-------------------------------------------
while True:
   ec = (input("Informe o seu estado civil:"))
   if (ec in "scvd" ):
       break
   else: 
       print("Erro")

