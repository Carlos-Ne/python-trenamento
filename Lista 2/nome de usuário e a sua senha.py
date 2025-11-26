'''
Faça um programa que leia um nome de usuário e
a sua senha e não aceite a senha igual ao nome
do usuário, mostrando uma mensagem de erro e
voltando a pedir as informações.
'''
while True:
    n_u = str(input("DIgite o nome do usuario:"))
    s = str(input("Digite a sua senha:"))
    if (n_u == s):
        print("Ah AH, vo.. voce na.. nao disse a palavra magica. AH AH, vo...")
    else:
        break
    
print("Infomaçoes certas")
