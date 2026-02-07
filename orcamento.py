import csv

print("=== Orçamento Imobiliária R.M ===")

# Entrada de dados
tipo = input("Tipo de imóvel (apartamento / casa / estudio): ").lower()

valor = 0

# Valor base
if tipo == "apartamento":
    valor = 700
elif tipo == "casa":
    valor = 900
elif tipo == "estudio":
    valor = 1200
else:
    print("Tipo de imóvel inválido")
    exit()

# Quartos (não se aplica a estúdio)
if tipo != "estudio":
    quartos = int(input("Quantidade de quartos (1 ou 2): "))
    if tipo == "apartamento" and quartos == 2:
        valor += 200
    elif tipo == "casa" and quartos == 2:
        valor += 250

# Garagem para casa e apartamento
if tipo in ["apartamento", "casa"]:
    garagem = input("Deseja garagem? (s/n): ").lower()
    if garagem == "s":
        valor += 300

# Vagas para estúdio 
if tipo == "estudio":
    vagas = int(input("Quantidade de vagas de estacionamento (0 ou mais): "))
    if vagas >= 2:
        valor += 250  # valor das 2 primeiras vagas
        vagas_extras = vagas - 2
        valor += vagas_extras * 60
    else:
        valor += 0  # nenhuma vaga adicionada

# Desconto
if tipo == "apartamento":
    criancas = input("Possui crianças? (s/n): ").lower()
    if criancas == "n":
        valor -= valor * 0.05

# Contrato
contrato = 2000
parcelas = 5
valor_parcela = contrato / parcelas

# Resultado
print("\n--- ORÇAMENTO FINAL ---")
print(f"Aluguel mensal: R$ {valor:.2f}")
print(f"Contrato: R$ {contrato:.2f}")
print(f"Parcelado em {parcelas}x de R$ {valor_parcela:.2f}")

# Gerar CSV
with open("orcamento_12_meses.csv", "w", newline="") as arquivo:
    writer = csv.writer(arquivo)
    writer.writerow(["Mês", "Valor do Aluguel"])
    for mes in range(1, 13):
        writer.writerow([mes, f"{valor:.2f}"])

print("Arquivo orcamento_12_meses.csv gerado com sucesso!")
