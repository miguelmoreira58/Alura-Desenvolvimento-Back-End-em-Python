while True:
    nome_usuario = input("Digite seu nome de usuário: ")
    senha = input("Digite sua senha: ")

    if len(nome_usuario) < 5:
        print("\nO nome de usuário deve ter pelo menos 5 caracteres.")
        continue #pulando para o próximo if

    if len(senha) < 8:
        print("\nA senha deve ter pelo menos 8 caracteres.")
        continue

    print("\nCadastro realizado com sucesso!")
    break