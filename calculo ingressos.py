
qtde_pessoa = 30000
total = 0


for i in range(1,qtde_pessoa,1):
    if (i <= 5000):
        valor = i * 10
        total = total + valor
    elif (i <=20000):
        valor = i * 20
        total = total + valor
    else:
        valor = i * 30
        total + total + valor

print(f"o total arrecadado é {total}")