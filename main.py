from imovel import Imovel
from contrato import Contrato
from orcamento import Orcamento

print("=== ORÇAMENTO DE ALUGUEL - IMOBILIÁRIA R.M ===")

print("\nTipos de Imóvel:")
print("1 - Apartamento")
print("2 - Casa")
print("3 - Estúdio")

try:
    tipo = int(input("Escolha o tipo de imóvel: "))

    imovel = Imovel(tipo)
    valor_aluguel = imovel.calcular()

    contrato = Contrato()
    parcelas, valor_parcela = contrato.parcelar()

    orcamento = Orcamento(valor_aluguel, contrato)
    orcamento.exibir(parcelas, valor_parcela)

    gerar = input("Deseja gerar o arquivo CSV? (S/N): ").upper()
    if gerar == "S":
        orcamento.gerar_csv()

except ValueError as erro:
    print(f"Erro: {erro}")