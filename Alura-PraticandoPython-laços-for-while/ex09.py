livros = [
    {"nome": "1984", "estoque": 5},
    {"nome": "Dom Casmurro", "estoque": 0},
    {"nome": "O Pequeno Príncipe", "estoque": 3},
    {"nome": "O Hobbit", "estoque": 0},
    {"nome": "Orgulho e Preconceito", "estoque": 2}
]

"""
for livro in livros:
    if "estoque" == 0: #O ERRO está na forma de pedir
        break
    else:
        print(livro)
"""

for livro in livros:

    if livro["estoque"] == 0:
        continue #dê sequencia sem mencionar o livro com estoque 0
    print(f"Livro disponível: {livro['nome']}")