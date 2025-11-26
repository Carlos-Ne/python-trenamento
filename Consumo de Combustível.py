'''
Consumo de Combustível
Um motorista de taxi deseja calcular o rendimento de seu carro 
na praça. Sabendo-se que o preço do combustível é de R$ 2,50, 
escreva um algoritmo para ler: a marcação do odômetro (Km) no
início do dia, a marcação (Km) no final do dia, o número de 
litros de combustível gasto e o valor total (R$) recebido dos 
passageiros. Calcular e escrever: a média do consumo em Km/L 
e o lucro (líquido) do dia.
'''
odometroInicial = float(input("Digite a marcaçao do odometro no inicio do dia (Km):"))
odometroFinal = float(input("Digite a marcaçao do odometro no final do dia (Km):"))
ListrosGastos = float(input("Digite o numero de litros de combustivel gasto:"))
ValorRecebido = float(input("Digite o valor total recebido dos passageiros (RS):"))
distancia = odometroFinal - odometroInicial
precoLitro = 2.50
consumoMedio = distancia / ListrosGastos
custoCombustivel = ListrosGastos * precoLitro
Lucro = ValorRecebido - custoCombustivel

print("====================================================")
print("Distancia percorrida:", distancia, "Km")
print("Media de consumo:", consumoMedio, "Km/L")
print("Custo com combustivel:RS", custoCombustivel)
print("Lucro liquido do dia:RS", Lucro)
