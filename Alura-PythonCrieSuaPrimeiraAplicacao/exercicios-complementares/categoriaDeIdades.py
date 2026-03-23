usuario_idade = int(input('Qual a sua idade? '))

"""
if usuario_idade <= 12:
    print('É uma criança')
elif (usuario_idade > 12) and (usuario_idade < 18):
    print('É um adolescente')
else:
    print('É um adulto')
"""

if 0 < usuario_idade <= 12:
    print('Criança')
elif 12 < usuario_idade < 18:
    print('Adolescente')
elif usuario_idade >= 18:
    print('Adulto')
else:
    print('Valor invalido')
