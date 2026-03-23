"""
num1 = float(input("Digite o primeiro número: "))

operador = input("Escolha a operação (+, -, *, /): ")


if operador == "+":
    num2 = float(input("Digite o segundo número: "))

    soma = num1+num2
    print(soma)

elif operador == "-":
    num2 = float(input("Digite o segundo número: "))

    sub = num1-num2
    print(sub)

elif operador == "*":
    num2 = float(input("Digite o segundo número: "))

    multi = num1*num2
    print(multi)

elif operador == "/":
    num2 = float(input("Digite o segundo número: "))

    div = num1/num2
    print(div)
else:
    print("Sinal invalido")
"""

def soma(val1,val2):

    return val1+val2

def sub(val1,val2):

    return val1-val2

def multi(val1,val2):

    return val1*val2

def div(val1,val2):

    if val2 == 0:
        raise ZeroDivisionError
    return val1/val2

def calculadora():
    try:
        num1 = float(input("Digite o primeiro número: "))
        operacao = input("Escolha a operação (+, -, *, /): ")
        num2 = float(input("Escolha o segundo número: "))

        if operacao == "+":
            resultado = soma(num1,num2)
        elif operacao == "-":
            resultado = sub(num1,num2)
        elif operacao == "*":
            resultado = multi(num1,num2)
        elif operacao == "/":
            resultado = div(num1,num2)
        else:
            print("Opção inválida!")
            return
        
        print(f"Resultado: {resultado}")
    except ValueError:
        print("Erro: Entrada inválida. Digite apenas números.")
    except ZeroDivisionError:
        print("Erro: Divisão por zero não é permitida.")

calculadora()