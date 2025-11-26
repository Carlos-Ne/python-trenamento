'''
Faça um programa que peça uma nota, entre zero e dez. Mostre uma mensagem caso o valor seja inválido e continue pedindo até que o usuário informe um valor válido
'''
while True: #repita para sempre

    nota = int(input("Informe um valor:")) #inclusao do valor
    if nota >= 10 or nota<=0 : #teste
        print("Valor Nao Permitido!")
    else:
        break
print("valor correto!")
