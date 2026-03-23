"""
def bom_dia():
    return print("Bom dia")

def boa_tarde():
    return print("Boa tarde")

def boa_noite():
    return print("Boa noite")

hora_atual = int(input("Digite a hora atual (0-23): "))

if hora_atual < 12:
    bom_dia()
elif 12 <= hora_atual < 18:
    boa_tarde()
else:
    boa_noite()
"""

def saudacao(hora):
    if hora < 12:
        return "Bom dia!"
    elif hora < 18:
        return "Boa tarde!"
    else:
        return "Boa noite!"
    
hora_atual = int(input("Digite a hora atual (0-23): "))

print(saudacao(hora_atual))