# Sistema simples de cadastro de alunos
# Conceitos: listas, while, for e condicionais.

print("************************************************")
print("Bem-vindo ao sistema de cadastro de alunos")
print("************************************************")

# A lista fica fora do while para preservar os cadastros durante a execução.
alunos = []

while True:
    print("\nEscolha uma das opções abaixo:")
    print("1. Cadastrar aluno")
    print("2. Consultar aluno")
    print("3. Listar alunos cadastrados")
    print("4. Sair")
    print("************************************************")

    opcao = input("Digite a opção desejada: ")

    if opcao == "1":
        print("\nVocê escolheu cadastrar um aluno.")

        while True:
            nome = input("Digite o nome do aluno: ")
            idade = input("Digite a idade do aluno: ")
            matricula = input("Digite a matrícula do aluno: ")

            # Cada aluno é armazenado como uma lista dentro da lista principal.
            alunos.append([nome, idade, matricula])
            print("Aluno cadastrado com sucesso!")

            adicionar = input("Deseja adicionar mais algum aluno? (sim/não): ")
            if adicionar.lower() != "sim":
                print("Cadastro concluído.")
                break

    elif opcao == "2":
        busca = input("Digite o nome do aluno que deseja consultar: ")
        encontrado = False

        for aluno in alunos:
            if aluno[0].lower() == busca.lower():
                print(
                    "Nome:", aluno[0],
                    "| Idade:", aluno[1],
                    "| Matrícula:", aluno[2]
                )
                encontrado = True

        if not encontrado:
            print("Aluno não encontrado.")

    elif opcao == "3":
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            print("\nAlunos cadastrados:")
            for aluno in alunos:
                print(
                    "Nome:", aluno[0],
                    "| Idade:", aluno[1],
                    "| Matrícula:", aluno[2]
                )

    elif opcao == "4":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
