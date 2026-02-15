import csv

class Orcamento:
    def __init__(self, valor_aluguel, contrato):
        self.valor_aluguel = valor_aluguel
        self.contrato = contrato

    def exibir(self, parcelas, valor_parcela):
        print("\n=== RESUMO DO ORÇAMENTO ===")
        print(f"Valor do aluguel mensal: R$ {self.valor_aluguel:.2f}")
        print(f"Contrato imobiliário: R$ {self.contrato.valor_contrato:.2f}")
        print(f"{parcelas}x de R$ {valor_parcela:.2f}")
        print(f"Total anual (12 meses): R$ {self.valor_aluguel * 12:.2f}")

    def gerar_csv(self):
        with open("orcamento_aluguel.csv", "w", newline="", encoding="utf-8") as arquivo:
            writer = csv.writer(arquivo)
            writer.writerow(["Parcela", "Valor Mensal"])

            for i in range(1, 13):
                writer.writerow([i, f"R$ {self.valor_aluguel:.2f}"])

        print("\nArquivo 'orcamento_aluguel.csv' gerado com sucesso!")