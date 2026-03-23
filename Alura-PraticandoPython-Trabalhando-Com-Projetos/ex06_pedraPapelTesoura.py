import random

def pedra_papel_tesoura():
    opcoes = ['pedra','papel','tesoura']
    escolha_do_bot = random.choice(opcoes) #o bot escolhe entre pedra papel e tesoura
    escolha_do_jogador = input("Escolha: pedra, papel ou tesoura? ").lower() #o usuario escolhe entre pedra papel ou tesoura 
                                                                             #usamos lower() pra tudo ficar em minusculo
                                                                             #e não ter erros de digitação
    
    if escolha_do_jogador not in opcoes:
        print('Escolha invalida!')
        return
    
    print(f'Computador escolheu: {escolha_do_bot}') #estou mostrando ao usuario a escolha que o bot fez

    if escolha_do_jogador == escolha_do_bot:
        print('Empate!')
    
    elif (
        (escolha_do_jogador == 'pedra' and escolha_do_bot == 'tesoura') or
        (escolha_do_jogador == 'papel' and escolha_do_bot == 'pedra') or
        (escolha_do_jogador == 'tesoura' and escolha_do_bot == 'papel')
    ):
        print('Você venceu!')

    else:
        print('Você perdeu!')

pedra_papel_tesoura()