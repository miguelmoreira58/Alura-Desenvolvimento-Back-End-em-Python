#1 - Crie uma lista para cada informação a seguir:
"""
numeros = [1,2,3,4,5,6,7,8,9,10]
nomes = ['Alberto','Mario','Jonas','Felipe']
anos = [2002,2026]
"""

#2 - Crie uma lista e utilize um loop for para percorrer todos os elementos da lista.
"""
lista_de_numeros = [1,2,3,4,5,6,7,8,9,10]

for numero in lista_de_numeros:
    print(numero)
"""

#3 - Utilize um loop for para calcular a soma dos números ímpares de 1 a 10.
"""
numeros = [1,2,3,4,5,6,7,8,9,10]
soma = 0

for numero in numeros:

    if numero %2 != 0: #se o numero for impar
        soma += numero #adicionando com += a soma

print(soma)
"""

#4 - Utilize um loop for para imprimir os números de 1 a 10 em ordem decrescente.
"""
for i in range(10, 0, -1):
    print(i)
"""

#5 - Solicite ao usuário um número e, em seguida, utilize um loop for para imprimir a tabuada desse número, indo de 1 a 10.
"""
numero_tabuda = int(input("Diga um numero: "))

for i in range(1, 11): #criando um loop com range de 1 a 11 (dez operações)
    
    resultado = numero_tabuda*i
    print(f"{numero_tabuda} x {i} = {resultado}")
"""

#6 - Crie uma lista de números e utilize um loop for para calcular a soma de todos os elementos. 
# Utilize um bloco try-except para lidar com possíveis exceções.

lista_de_numeros = [1,2,3, 'mari',5]

soma = 0

try:
    for numero in lista_de_numeros:
        soma += numero

    print(soma)
except Exception as erro:
    print(f"Ocorreu um {erro}!!!")

#7 - Construa um código que calcule a média dos valores em uma lista. 
# Utilize um bloco try-except para lidar com a divisão por zero, caso a lista esteja vazia.

lista_valores = [15,20,25,30]
soma_valores = 0

try:
    for valor in lista_valores:
        
        soma_valores += valor

    media = soma_valores / len(lista_valores)
    print(f"Média dos valores {media}")

except ZeroDivisionError:
    print("A lista está vazia, não é possível calcular a média.")
except Exception as erro:
    print(f"Ocorreu um {erro}!!!")