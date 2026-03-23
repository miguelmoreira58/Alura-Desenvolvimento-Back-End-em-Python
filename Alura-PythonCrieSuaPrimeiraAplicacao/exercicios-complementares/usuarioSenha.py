senha_correta = '134x'
usuario_correto = 'Miguel'

nome_do_usuario = input('Qual o seu nome? ')

senha = str(input('Digite a senha? '))

if senha == senha_correta and nome_do_usuario == usuario_correto:
    print('Conectado')
else:
    print('Credenciais invalidos.')