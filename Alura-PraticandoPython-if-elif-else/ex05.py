"""
despesas = float(input("Digite o total de despesas do mês (R$): "))

if despesas > 3000:
    print("Atenção! Você ultrapassou o limite do orçamento.")
else:
    print("Você ainda está dentro do orçamento.")
"""

limite = 3000

despesas = float(input("Digite o total de despesas do mês (R$): "))

if despesas > limite:
    print("Atenção! Você ultrapassou o limite do orçamento.")
else:
    print("Você ainda está dentro do orçamento.")
