"""
numeros = [10,9,8,7,6,5,4,3,2,1]

for numero in numeros:

    if numero % 2 == 0:
        print(f"Faltam apenas {numero} segundos - Não perca essa oportunidade!")
    else:
        print(f"A contagem continua {numero} segundos restantes")
    
print("Aproveite a promoção agora!")

#funcionou, mas tem um jeito mais preciso
"""

for segundos in range(10,0,-1):

    if segundos % 2 == 0: #se o resto for par
        print(f"Faltam apenas {segundos} segundos - Não perca essa oportunidade!")
    else: #se o resto for impar
        print(f"A contagem continua {segundos} segundos restantes")

print("Aproveite a promoção agora!")