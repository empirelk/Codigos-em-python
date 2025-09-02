#codigo para analise logica

ciaerea = "TAM"
valor = 1300



if (ciaerea == "gol") or (ciaerea == "TAM"):
    bonus  = valor * 0.15
else:
    bonus = valor * 0.05



print(f"o valor da passagem é {valor - bonus}")
