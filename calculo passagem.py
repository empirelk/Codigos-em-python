
 #calculo passagem

bilhete = 5 


viagens = int(input("qtde de viagens no dia: "))

for contador in range(1,viagens,1):
    print(f"apuração viagem {contador}")
    passageiros = int(input("qtde de passageiros transportados: "))
total =  + (passageiros * bilhete)


print(f"faturamento total de {viagens} é {float(total)}")