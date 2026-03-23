def validar_cpf(cpf):
    if len(cpf) != 11:
        return "Erro: o CPF deve ter 11 digitos"

    if not cpf.isdigit(): #se não for digito, funciona apenas com strings
        return "Erro: o CPF deve conter apenas números."

    return "CPF valido"

cpf = input('Digite o seu CPF: ')
print(validar_cpf(cpf))