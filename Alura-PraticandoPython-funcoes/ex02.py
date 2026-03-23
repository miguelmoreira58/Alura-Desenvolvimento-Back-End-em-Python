def qtd_caracteres(palavra):
    return len(palavra)

palavra = input("Digite uma palavra: ") #por padrão o INPUT é uma STRING

qtd = qtd_caracteres(palavra)

print(f"Essa palavra tem {qtd} caracteres.")