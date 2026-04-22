import os 

os.system ("cls")
aviao = [0] * 4
assentos = [0] * 4
reservas = []

LIMITE_RESERVAS = 20


def cadastrar_avioes():
    for i in range(4):
        aviao[i] = int(input(f"Informe o número do avião {i+1}: "))


def cadastrar_assentos():
    for i in range(4):
        assentos[i] = int(input(f"Informe a quantidade de assentos do avião {aviao[i]}: "))


def reservar_passagem():
    if len(reservas) >= LIMITE_RESERVAS:
        print("Limite máximo de reservas atingido!")
        return

    num = int(input("Informe o número do avião: "))

    if num not in aviao:
        print("Este avião não existe!")
        return

    i = aviao.index(num)

    if assentos[i] <= 0:
        print("Não há assentos disponíveis para este avião!")
        return

    nome = input("Informe o nome do passageiro: ")

    reservas.append({
        "numero_aviao": num,
        "nome_passageiro": nome
    })

    assentos[i] -= 1
    print("Reserva realizada com sucesso!")


def consultar_por_aviao():
    num = int(input("Informe o número do avião: "))

    if num not in aviao:
        print("Este avião não existe!")
        return

    encontrados = [r["nome_passageiro"] for r in reservas if r["numero_aviao"] == num]

    if not encontrados:
        print("Não há reservas realizadas para este avião!")
    else:
        print("Passageiros:")
        for nome in encontrados:
            print("-", nome)


def consultar_por_passageiro():
    nome = input("Informe o nome do passageiro: ")

    encontrados = [r["numero_aviao"] for r in reservas if r["nome_passageiro"].lower() == nome.lower()]

    if not encontrados:
        print("Não há reservas realizadas para este passageiro!")
    else:
        print("Reservas encontradas nos aviões:")
        for num in encontrados:
            print("-", num)


def menu():
    while True:
        print("\n--- Sweet Flight ---")
        print("1 - Registrar aviões")
        print("2 - Registrar assentos")
        print("3 - Reservar passagem")
        print("4 - Consultar por avião")
        print("5 - Consultar por passageiro")
        print("6 - Encerrar")

        op = int(input("Escolha uma opção: "))

        if op == 1:
            cadastrar_avioes()
        elif op == 2:
            cadastrar_assentos()
        elif op == 3:
            reservar_passagem()
        elif op == 4:
            consultar_por_aviao()
        elif op == 5:
            consultar_por_passageiro()
        elif op == 6:
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida!")

menu()


