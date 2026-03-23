#numero = -1
#for _ in range(3):  # Supondo um número máximo de tentativas (3) arbitrário
#    numero = int(input("Digite um número positivo: "))
#    if numero > 0:
#        break

#print("Você digitou:", numero)

"""
O loop FOR é utilizado quando já temos previamente o número de iterações que deverão ser realizadas;
ele é especialmente eficaz ao percorrer elementos em sequencias (listas, tuplas, strings ou ranges...)


o loop WHILE é utilizado quando o numero de iterações NÂO É conhecido mas depende de uma condição para
manter o código em repetição.
"""

numero = -1
while numero <= 0:
    numero = int(input("Digite um número positivo: "))

print("Você digitou:", numero)