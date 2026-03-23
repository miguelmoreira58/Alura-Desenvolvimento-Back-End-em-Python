texto = input('Digite um texto: ')

palavras_longas = [] #criei uma lista vazia

for palavra in texto.split(): #para cada palavra no texto, separe
    if len(palavra) > 10: #se o tamanho da palavra for maior que dez:
        palavras_longas.append(palavra) #adicione a palavra na lista palavras_longas

if palavras_longas: #se houverem palavras longas
    print('Palavras longas encontradas: ')
    
    for palavra in palavras_longas: #para cada palavra na lista palavras_longas
        print(palavra) #mostre a palavra

else: #caso não houverem palavras longas:
    print('Nenhuma palavra longa foi encontrada no texto')

