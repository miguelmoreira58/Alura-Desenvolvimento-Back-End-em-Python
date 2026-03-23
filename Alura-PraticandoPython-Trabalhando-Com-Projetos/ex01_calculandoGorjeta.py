"""
def calculando_gorjeta(gorjeta,valor_da_conta):
 
    valor_da_gorjeta = (gorjeta/100)*valor_da_conta
    
    total_a_pagar = (valor_da_gorjeta + valor_da_conta)

    return f"O valor da gorjeta é {valor_da_gorjeta}\nO total a pagar é {total_a_pagar}"



valor_da_conta = float(input("Digite o valor da conta: "))
porcentagem_gorjeta = float(input('Digite a porcentagem da gorjeta: '))

print(calculando_gorjeta(porcentagem_gorjeta,valor_da_conta))
"""

valor_conta = float(input('Digite o valor da conta: '))
porcentagem_gorjeta = float(input('Digite a porcentagem da gorjeta: '))

gorjeta = (porcentagem_gorjeta/100)*valor_conta

total_a_pagar = valor_conta + gorjeta

print(f'Valor da gorjeta: R$ {gorjeta: .2f}')
print(f'Total a pagar: R$ {total_a_pagar: .2f}')