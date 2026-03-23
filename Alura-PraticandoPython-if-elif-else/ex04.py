peso = float(input("Peso: "))
altura = float(input("Altura: "))

imc = (peso/(altura ** 2))

if imc < 18.5:
    print(f"Seu IMC é {imc}")
    print("Você está abaixo do peso")

elif imc <= 25:
    print(f"Seu IMC é {imc}")
    print("Você está com o peso normal")

elif imc >= 25:
    print(f"Seu IMC é {imc}")
    print("Você está acima do peso")