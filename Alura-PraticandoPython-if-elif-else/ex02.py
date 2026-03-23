atvA = int(input("Informe os dias para a atividade A: "))
atvB = int(input("Informe os dias para a atividade B: "))
atvC = int(input("Informe os dias para a atividade C: "))

if (atvA >= 0 and atvB >= 0 and atvC >= 0):
    
    tempoTotal = atvA+atvB+atvC
    
    print(f"A projeto durou {tempoTotal} dias.")
    
else:
    print("Erro: os dias não podem ser negativos.")