coordenadas_x = int(input('Diga a coordenada de X: '))
coordenadas_y = int(input('Diga a coordenada de Y: '))

if (coordenadas_x > 0) and (coordenadas_y > 0):
    print('Primeiro quadrante')
elif (coordenadas_x < 0) and (coordenadas_y > 0):
    print('Segundo quadrante')
elif (coordenadas_x < 0) and (coordenadas_y < 0):
    print('Terceiro quadrante')
elif (coordenadas_x > 0) and (coordenadas_y < 0):
    print('Quarto quadrante')
else:
    print('O ponto está localizado no eixo ou origem')