#calculo inss


conf = "S"
while (conf == "s" or conf == "S"):


    vinss = float(input("digite o valor do salario: "))
    if (vinss <= 1518):
        desconto = vinss * 0.75
    elif (vinss <= 2793.88):
        desconto = vinss * 0.9
    elif (vinss <= 4190.83):
        desconto = vinss * 0.12
    else:
        desconto = vinss * 0.14
    print()
    print(f"o valor do inss sera {vinss} tera a aliquota de {desconto} ")
    print()
    conf = str(input("desaja novo calculo? (s/n)? "))
