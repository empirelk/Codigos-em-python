#codigo para calcular desconto de compra


prod1 = str(input("nome do produto1: "))
setor1 = str(input("nome do steor1: "))
valor1 = float(input("valor do produto1: "))

prod2 = str(input("nome do produto2: "))
setor2 = str(input("nome do setor2: "))
valor2 = float(input("valor do produto2: "))

if (setor1 == "eletrodomestico") and (setor2 == "eletrodomestisco"):
    vdesconto = (valor1 + valor2) * 0.25
    vtotal = (valor1 + valor2) - vdesconto
else:
     vdesconto = (valor1 + valor2) * 0.10
     vtotal = (valor1 + valor2) - vdesconto
     print(f"o valor total spago sera {vtotal} tendo um desconto de {vdesconto}")

     