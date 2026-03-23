"""
hora = int(input("Digite a hora atual (formato 24 horas): "))

if hora >= 8 and hora < 18:
    print("Dentro do horário permitido.")
else:
    print("Acesso negado.")
"""

hora = int(input("Digite a hora atual (formato 24 horas): "))

if 8 <= hora < 18:
    print("Dentro do horário permitido.")
else:
    print("Acesso negado.")