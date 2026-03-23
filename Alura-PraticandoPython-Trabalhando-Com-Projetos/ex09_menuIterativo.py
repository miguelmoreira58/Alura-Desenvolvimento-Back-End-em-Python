
"""
def menu():
    print("1 - Adicionar uma tarefa")
    print("2 - Visualizar a lista de tarefas")
    print("3 - Remover uma tarefa da lista")
    print("4 - Sair do programa")


tarefas = ['molho']
opcao = 0

while opcao != 4:
    menu()
    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        nova_tarefa = input("Digite uma nova tarefa: ")

        nova_tarefa.append
    elif opcao == 2:
        print(tarefas)
    elif opcao == 3:
        print("Você escolheu a opcao 3")
    elif opcao == 4:
        break
    else:
        print("Opção inválida.")
"""

def gerenciador_tarefas():
    tarefas = []
 
    while True:
        print("\n1. Adicionar tarefa")
        print("2. Visualizar tarefas")
        print("3. Remover tarefa")
        print("4. Sair")
        
        opcao = input("Escolha uma opção: ")
 
        if opcao == "1":
            tarefa = input("Digite a tarefa: ").strip()
            if tarefa:  # Verifica se a string não está vazia
                tarefas.append(tarefa)
                print("Tarefa adicionada!")
            else:
                print("Erro: A tarefa não pode estar vazia.")
 
        elif opcao == "2":
            if tarefas:
                print("\nTarefas:")
                for i, tarefa in enumerate(tarefas, 1):
                    print(f"{i}. {tarefa}")
            else:
                print("Nenhuma tarefa cadastrada.")
 
        elif opcao == "3":
            if not tarefas:
                print("Erro: Nenhuma tarefa para remover.")
                continue
 
            try:
                indice = int(input("Digite o número da tarefa a ser removida: ")) - 1
                if 0 <= indice < len(tarefas):
                    removida = tarefas.pop(indice)
                    print(f"Tarefa '{removida}' removida!")
                else:
                    print("Erro: Índice inválido! Digite um número válido.")
            except ValueError:
                print("Erro: Entrada inválida! Digite um número.")
 
        elif opcao == "4":
            print("Saindo do gerenciador de tarefas. Até mais!")
            break
 
        else:
            print("Erro: Opção inválida! Escolha uma opção entre 1 e 4.")
 
gerenciador_tarefas()