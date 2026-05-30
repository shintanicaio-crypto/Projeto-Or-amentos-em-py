import csv

# pre set das definições do imovel
class Imovel:
    def __init__(self, tipo, quartos=1, garagem="n", vagas_estudio=0, possui_criancas="s"):
        self.tipo = tipo
        self.quartos = quartos
        self.garagem = garagem
        self.vagas_estudio = vagas_estudio
        self.possui_criancas = possui_criancas

# pre set das definições do orçamento
class Orcamento:
    def __init__(self, imovel):
        self.imovel = imovel
        self.valor_contrato = 2000

    def calc_aluguel(self):
        total = 0

        if self.imovel.tipo == "ap":
            total = 700

            if self.imovel.quartos == 2:
                total += 200

            if self.imovel.garagem == "s":
                total += 300

            if self.imovel.possui_criancas == "n":
                total -= total * 0.05

        elif self.imovel.tipo == "casa":
            total = 900

            if self.imovel.quartos == 2:
                total += 250

            if self.imovel.garagem == "s":
                total += 300

        elif self.imovel.tipo == "estudio":
            total = 1200

            if self.imovel.vagas_estudio >= 2:
                total += 250

                if self.imovel.vagas_estudio > 2:
                    vagas_extras = self.imovel.vagas_estudio - 2
                    total += vagas_extras * 60
        return total

    def calc_parcela_contrato(self, parcelas):
        return self.valor_contrato / parcelas
    
    # modelo de geração do csv, onde é criado um arquivo com o valor do aluguel mensal para cada mês do ano
    def gerar_csv(self, aluguel_mensal, parcelas):
        with open("orcamento.csv", "w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["Mês", "Valor do Aluguel", "Contrato (R$)"])

            preco_parcela= self.valor_contrato / parcelas

            for mes in range(1, 13):
                escritor.writerow([mes, f"R$ {aluguel_mensal:.2f}", f"R$ {preco_parcela:.2f}" if mes <= parcelas else "R$ 0.00"  ])

#sistema de repetição para garantir que o usuário insira uma opção válida
def ler_opcao(mensagem, opcoes_validas):
    while True:
        resposta = input(mensagem).strip().lower()

        if resposta in opcoes_validas:
            return resposta

        print("Opção inválida. Tente novamente.")

def ler_num(mensagem, minimo, maximo=None):
    while True:
        try:
            numero = int(input(mensagem))

            if numero < minimo:
                print(f"Número inválido. Digite um valor maior ou igual a {minimo}.")
            elif maximo is not None and numero > maximo:
                print(f"Número inválido. Digite um valor entre {minimo} e {maximo}.")
            else:
                return numero

        except ValueError:
            print("Entrada inválida. Digite apenas números, tente novamente.")


#print dos resultados do orçamento para o usuário
def exibir_resultado(aluguel, valor_contrato, parcelas, parcela_contrato):
    print("\n=== Resultado do Orçamento ===")
    print(f"Valor mensal do aluguel: R$ {aluguel:.2f}")
    print(f"Valor do contrato imobiliário: R$ {valor_contrato:.2f}")
    print(f"Contrato parcelado em {parcelas}x de R$ {parcela_contrato:.2f}")


#coleta de dados do usuário
def main():
    print(" Sistema de Orçamento de Aluguel - R.M Imobiliária ")

    tipo = ler_opcao("Digite o tipo de imóvel (ap, casa ou estudio): ", ["ap", "casa", "estudio"])

    quartos = 1
    garagem = "nao"
    vagas_estudio = 0
    possui_criancas = "sim"

    if tipo == "ap":
        quartos = ler_num("Quantidade de quartos (1 ou 2): ", 1, 2)
        garagem = ler_opcao("Precisa de garagem? (s/n): ", ["s", "n"])
        possui_criancas = ler_opcao("Possui crianças? (s/n): ", ["s", "n"])

    elif tipo == "casa":
        quartos = ler_num("Quantidade de quartos (1 ou 2): ", 1, 2)
        garagem = ler_opcao("Precisa de garagem? (s/n): ", ["s", "n"])

    elif tipo == "estudio":
        vagas_estudio = ler_num("Quantidade de vagas de estacionamento: ", 0)

    parcelas = ler_num("Deseja parcelar o valor do contrato? (1 até 5): ", 1, 5)

    imovel = Imovel(tipo, quartos, garagem, vagas_estudio, possui_criancas)
    orcamento = Orcamento(imovel)

    aluguel = orcamento.calc_aluguel()
    parcela_contrato = orcamento.calc_parcela_contrato(parcelas)

    exibir_resultado(aluguel, orcamento.valor_contrato, parcelas, parcela_contrato)

    orcamento.gerar_csv(aluguel, parcelas)

if __name__ == "__main__":
    main()