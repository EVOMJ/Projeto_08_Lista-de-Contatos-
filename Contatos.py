
contatos = []  # lista que armazena dicionários de contatos

while True:
    print("\n=== LISTA DE CONTATOS ===")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Remover contato")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    # --- ADICIONAR ---
    if opcao == "1":
        print("\n--- Adicionar Contato ---")
        nome = input("Nome: ").strip()
        email = input("Email: ").strip()
        telefone = input("Telefone: ").strip()

        # validação simples
        if nome == "":
            print("⚠ O nome não pode estar vazio.")
            continue

        contato = {
            "nome": nome,
            "email": email,
            "telefone": telefone
        }

        contatos.append(contato)
        print(f"✔ Contato '{nome}' adicionado com sucesso!")

    # --- LISTAR ---
    elif opcao == "2":
        print("\n--- Lista de Contatos ---")
        if len(contatos) == 0:
            print("Nenhum contato cadastrado.")
        else:
            for i, c in enumerate(contatos, start=1):
                print(f"{i}. {c['nome']} — {c['email']} — {c['telefone']}")

    # --- REMOVER ---
    elif opcao == "3":
        print("\n--- Remover Contato ---")
        nome_remover = input("Digite o nome do contato que deseja remover: ")

        encontrou = False
        for c in contatos:
            if c["nome"].lower() == nome_remover.lower():
                contatos.remove(c)
                encontrou = True
                print(f"✔ Contato '{nome_remover}' removido com sucesso!")
                break

        if not encontrou:
            print("⚠ Contato não encontrado.")

    # --- SAIR ---
    elif opcao == "4":
        print("\nEncerrando o programa")
        break

    # --- OPÇÃO INVÁLIDA ---
    else:
        print("⚠ Opção inválida! Tente novamente.")
