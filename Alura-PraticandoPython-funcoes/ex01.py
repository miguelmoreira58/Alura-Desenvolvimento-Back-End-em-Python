"""
def idade_correspondente(parametro_ano_nascimento,parametro_ano_atual):
    return parametro_ano_atual - parametro_ano_nascimento

ano_nascimento = int(input("Digite o ano de nascimento: "))

ano_atual = int(input("Digite o ano atual: "))

idade = idade_correspondente(ano_nascimento,ano_atual)

print(f"A idade é {idade} anos.")
"""

def calcular_idade(ano_nascimento,ano_atual):
    return ano_atual - ano_nascimento

ano_nascimento = int(input("Digite o ano de nascimento: "))

ano_atual = int(input("Digite o ano atual: "))

idade = calcular_idade(ano_nascimento,ano_atual)

print(f"A idade é {idade} anos.")