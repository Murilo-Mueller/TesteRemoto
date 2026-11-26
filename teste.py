#Vou desenvolver meu código de teste para revisão
# Lista principal que armazenará os motores (simulando o banco de dados)
motores = []
proximo_id = 1


def cadastrar_motor():
    global proximo_id
    print("\n--- CADASTRAR NOVO MOTOR ---")

    modelo = input("Modelo do motor (ex: WEG W22): ")
    potencia = input("Potência em CV (ex: 5.0): ")
    tensao = input("Tensão em Volts (ex: 220/380V): ")
    rpm = input("Rotação em RPM (ex: 1750): ")

    # Cria um dicionário representando o motor
    motor = {
        "id": proximo_id,
        "modelo": modelo,
        "potencia": potencia,
        "tensao": tensao,
        "rpm": rpm,
    }

    # Adiciona o motor na lista (array)
    motores.append(motor)
    proximo_id += 1
    print("✅ Motor cadastrado com sucesso!")


def listar_motores():
    print("\n--- LISTA DE MOTORES CADASTRADOS ---")
    if not motores:
        print("Nenhum motor cadastrado no momento.")
        return

    for m in motores:
        print(
            f"ID: {m['id']} | Modelo: {m['modelo']} | Potência: {m['potencia']} CV | Tensão: {m['tensao']} | RPM: {m['rpm']}"
        )


def buscar_motor():
    print("\n--- BUSCAR MOTOR POR ID ---")
    if not motores:
        print("Nenhum motor cadastrado.")
        return

    try:
        id_busca = int(input("Digite o ID do motor: "))
        for m in motores:
            if m["id"] == id_busca:
                print(f"\nMotor encontrado:")
                print(f"ID: {m['id']}")
                print(f"Modelo: {m['modelo']}")
                print(f"Potência: {m['potencia']} CV")
                print(f"Tensão: {m['tensao']}")
                print(f"RPM: {m['rpm']}")
                return
        print("❌ Motor não encontrado com esse ID.")
    except ValueError:
        print("⚠️ Por favor, digite um número válido.")


def excluir_motor():
    print("\n--- EXCLUIR MOTOR ---")
    if not motores:
        print("Nenhum motor cadastrado.")
        return

    try:
        id_excluir = int(input("Digite o ID do motor que deseja excluir: "))
        for i, m in enumerate(motores):
            if m["id"] == id_excluir:
                removido = motores.pop(i)
                print(
                    f"🗑️ Motor '{removido['modelo']}' (ID: {removido['id']}) removido com sucesso!"
                )
                return
        print("❌ Motor não encontrado com esse ID.")
    except ValueError:
        print("⚠️ Por favor, digite um número válido.")


def menu():
    while True:
        print("\n===============================")
        print("   SISTEMA DE MOTORES (TESTE)  ")
        print("===============================")
        print("1. Cadastrar Motor")
        print("2. Listar Motores")
        print("3. Buscar Motor por ID")
        print("4. Excluir Motor")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_motor()
        elif opcao == "2":
            listar_motores()
        elif opcao == "3":
            buscar_motor()
        elif opcao == "4":
            excluir_motor()
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("⚠️ Opção inválida! Tente novamente.")


# Ponto de partida do programa
if __name__ == "__main__":
    menu()