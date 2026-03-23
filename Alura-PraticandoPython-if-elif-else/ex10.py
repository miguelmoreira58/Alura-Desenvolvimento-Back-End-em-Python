"""
renda_mensal = float(input("Digite o valor da renda mensal: "))

valor_parcela = float(input("digite o valor da parcela desejada: "))


if renda_mensal > 2000 and valor_parcela <= 0.3 * renda_mensal: #30% da renda mensal
    print("emprestimo aprovado")
elif renda_mensal <= 2000:
    print("renda insuficiente")
else:
    print("parcela acima de 30% da renda")
"""

renda = float(input("Digite o valor da sua renda mensal: "))
parcela = float(input("Digite o valor da parcela desejada: "))

if renda > 2000 and parcela <= 0.3 * renda:
    print("Empréstimo aprovado!")
elif renda <= 2000:
    print("Empréstimo negado: renda insuficiente.")
else:
    print("Empréstimo negado: parcela acima de 30% da renda.")
