#codigo para calculo IR

conf = "S"
while (conf == "s" or conf == "S"):




    vsalario = float(input("digite o salario: "))
    if (vsalario <= 2428.80):
        # caso verdadeiro
        desconto = vsalario *  0 - 0
    elif (vsalario <= 2826.65):
         # caso verdadeiro
        desconto = vsalario *  0.75 - 182.16
    elif (vsalario <= 3751.06):
        desconto = vsalario * 0.15 - 394.16
    elif (vsalario <= 4664.68):
        desconto = vsalario * 0.225 - 675.49
    else:
        desconto = vsalario * 0.275 - 908.73
        print ()
        print(f"o valor do salario {vsalario}, tera desconto de {desconto}")
        print()
        conf = str(input("desaja novo calculo? (s/n)? "))