class Imovel:
    def __init__(self, tipo):
        self.tipo = tipo
        self.valor = 0

    def calcular(self):
        # APARTAMENTO
        if self.tipo == 1:
            self.valor = 700

            quartos = int(input("Quantidade de quartos (1 ou 2): "))
            if quartos == 2:
                self.valor += 200

            garagem = input("Deseja vaga de garagem? (S/N): ").upper()
            if garagem == "S":
                self.valor += 300

            criancas = input("Possui crianças? (S/N): ").upper()
            if criancas == "N":
                self.valor *= 0.95

        # CASA
        elif self.tipo == 2:
            self.valor = 900

            quartos = int(input("Quantidade de quartos (1 ou 2): "))
            if quartos == 2:
                self.valor += 250

            garagem = input("Deseja vaga de garagem? (S/N): ").upper()
            if garagem == "S":
                self.valor += 300

        # ESTÚDIO
        elif self.tipo == 3:
            self.valor = 1200

            vagas = int(input("Quantidade de vagas de estacionamento: "))
            if vagas >= 2:
                self.valor += 250
                vagas_extras = vagas - 2
                if vagas_extras > 0:
                    self.valor += vagas_extras * 60

        else:
            raise ValueError("Tipo de imóvel inválido.")

        return self.valor