"""
dicionario = {
    "nome": "Miguel", 
    "idade": 23, 
    "cidade": "Jundiaí"}

#atualizei a idade de 23 para 24
dicionario["idade"] = 24

#Adicione um campo de profissão para essa pessoa;
#dicionario["Profissão"] = "Programador"
# OU:
dicionario.update({"Profissão": "Programador"})

#Remova um item do dicionário.
del dicionario["Profissão"]

print(dicionario)


pessoa = {
    'nome': 'Amanda', 
    'idade': 19, 
    'cidade': 'São Luís'}

if 'nome' in pessoa:
    print("A chave 'nome' existe no dicionário.")
else:
    print("A chave 'nome' não existe no dicionário.")
"""

frase = "Python se tornou uma das linguagens de programação mais populares do mundo nos últimos anos."
contagem_palavras = {}
palavras = frase.split()
for palavra in palavras:
    contagem_palavras[palavra] = contagem_palavras.get(palavra, 0) + 1
print(contagem_palavras)