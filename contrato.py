class Contrato:
    def __init__(self):
        self.valor_contrato = 2000

    def parcelar(self):
        parcelas = int(input("Parcelar contrato em até quantas vezes (1 a 5): "))

        if parcelas < 1 or parcelas > 5:
            raise ValueError("O contrato pode ser parcelado apenas entre 1 e 5 vezes.")

        valor_parcela = self.valor_contrato / parcelas
        return parcelas, valor_parcela