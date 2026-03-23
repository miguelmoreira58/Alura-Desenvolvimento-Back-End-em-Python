"""
import random

numero_sorteado = random.randint(1,100)
escolha_do_usuario = 0

while numero_sorteado != escolha_do_usuario:

    escolha_do_usuario = int(input("Tente adivinhar o número (1-100): "))

    if escolha_do_usuario < numero_sorteado:
        print("Muito baixo! Tente novamente")
    elif escolha_do_usuario > numero_sorteado:
        print("Muito alto! Tente novamente")
    else:
        print(f"\nParabens! Você acertou o número {numero_sorteado}")
"""

"""
import random

numero_sorteado = random.randint(1,100)
escolha_do_usuario = int(input("Tente adivinhar o número (1-100): "))

while numero_sorteado != escolha_do_usuario: #enquanto o numero não for descoberto, o loop vai repetir

    if escolha_do_usuario < numero_sorteado and escolha_do_usuario >= 1:
        escolha_do_usuario = int(input("Muito baixo! Tente novamente: "))

    elif escolha_do_usuario > numero_sorteado and escolha_do_usuario <= 100:
        escolha_do_usuario = int(input("Muito alto! Tente novamente: "))
    
    else:
        print("Entrada inválida: Numero fora do intervalo! Digite um número entre 1 e 100.")
        escolha_do_usuario = int(input("\nTente adivinhar o número (1-100): "))
  
print(f"\nParabens! Você acertou o número {numero_sorteado}")
"""

import random
 
def adivinhar_numero():
    numero_secreto = random.randint(1, 100)
    tentativas = 0
 
    while True:
        try:
            palpite = int(input("Tente adivinhar o número (1-100): "))
 
            if not 1 <= palpite <= 100:
                raise ValueError("Número fora do intervalo! Digite um número entre 1 e 100.")
 
            tentativas += 1
 
            if palpite < numero_secreto:
                print("Muito baixo! Tente novamente.")
            elif palpite > numero_secreto:
                print("Muito alto! Tente novamente.")
            else:
                print(f"Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativas.")
                break
 
        except ValueError as e:
            print(f"Entrada inválida: {e}")
 
adivinhar_numero()