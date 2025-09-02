
# codigo para calculo icms

#aliquota 17%: es, sc, mt, ms, rs
#aliquota 18%: am, mg, sp
#aliquota 19%: ac, go, al, pa, se
#aliquota 19,5%: pr, ro
#aliquota 20,0%: rs, am, ce, df, pb, rr, to
#aliquota 20,50%: ba, pe
#aliquota 22,50%: pi
#aliquota 23%: ma

produto = str(input("Nome do produto: "))
vunit = float(input("Valor unitário: "))
vqtde = int(input("Quantidade: "))
vuf = str(input("Estado para envio (sigla): "))

vtotalnf = vunit * vqtde

if (vuf == "ES") or (vuf == "SC") or (vuf == "MT") or (vuf == "MS") or (vuf == "RS"):
    imposto = vtotalnf * 0.17
elif (vuf == "AM") or (vuf == "MG") or (vuf == "SP"):
    imposto = vtotalnf * 0.18
elif (vuf == "AC") or (vuf == "GO") or (vuf == "AL") or (vuf == "PA") or (vuf == "SE"):
    imposto = vtotalnf * 0.19
elif (vuf == "PR") or (vuf == "RO"):
    imposto = vtotalnf * 0.195   # 19,5%
elif (vuf == "RN") or (vuf == "AM") or (vuf == "CE") or (vuf == "DF") or (vuf == "PB") or (vuf == "RR") or (vuf == "TO"):
    imposto = vtotalnf * 0.20
elif (vuf == "BA") or (vuf == "PE"):
    imposto = vtotalnf * 0.205   # 20,5%
else:  # Caso seja "MA" ou qualquer outro não listado
    imposto = vtotalnf * 0.23

print(f"Imposto a recolher enviando ao estado {vuf} será de R${imposto:.2f}")


#calaculo para definir qtde de pacote em caixa


class Dimensao:
    def __init__(self, largura, altura, profundidade):
        self.largura = largura
        self.altura = altura
        self.profundidade = profundidade

class Caixa:
    def __init__(self, dimensao: Dimensao):
        self.dimensao = dimensao

    def calcular_pacotes(self, pacote: Dimensao) -> int:
        """Calcula a quantidade de pacotes que cabem na caixa."""
        qtd_largura = self.dimensao.largura // pacote.largura
        qtd_altura = self.dimensao.altura // pacote.altura
        qtd_profundidade = self.dimensao.profundidade // pacote.profundidade

        return int(qtd_largura * qtd_altura * qtd_profundidade)

# Exemplo de uso
if __name__ == "__main__":
    # Definindo dimensões da caixa (em cm)
    caixa = Caixa(Dimensao(largura=100, altura=50, profundidade=60))

    # Definindo dimensões do pacote (em cm)
    pacote = Dimensao(largura=20, altura=10, profundidade=15)

    qtd = caixa.calcular_pacotes(pacote)

    print(f"Quantidade máxima de pacotes na caixa: {qtd}")






