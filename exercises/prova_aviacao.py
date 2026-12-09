
# ============================================================
# SISTEMA DE RESERVAS DE VIAGENS DE AVIAO
# 1.ª ETAPA - FUNCIONAMENTO BASE
# ============================================================


# LISTAS: guardam os dados durante a execução do programa.
companhias = []
aeroportos = []
voos = []
passageiros = []
reservas = []


# ============================================================
# FUNCOES DE APOIO
# ============================================================

# FUNCAO: organiza uma tarefa que pode ser utilizada varias vezes.
def ler_opcao(mensagem):
    try:
        return int(input(mensagem))
    except ValueError:
        print("Digite uma opcao numerica.")
        return -1


def procurar(lista, chave, valor):
    # FOR: percorre os elementos de uma lista.
    for elemento in lista:
        if elemento[chave] == valor:
            return elemento
    return None


def voltar():
    input("\nPressione ENTER para continuar...")


# ============================================================
# GESTAO DA APLICACAO
# ============================================================

def cadastrar_companhia():
    codigo = input("Codigo da companhia: ").strip().upper()

    if procurar(companhias, "codigo", codigo) != None:
        print("Esta companhia ja existe.")
        return

    nome = input("Nome: ").strip()
    pais = input("Pais: ").strip()

    if nome == "" or pais == "" or codigo == "":
        print("Todos os campos sao obrigatorios.")
        return

    # DICIONARIO: guarda os dados de uma companhia por chaves.
    companhia = {
        "codigo": codigo,
        "nome": nome,
        "pais": pais,
        "ativa": True
    }

    companhias.append(companhia)
    print("Companhia cadastrada com sucesso.")


def alterar_companhia():
    codigo = input("Codigo da companhia: ").strip().upper()
    companhia = procurar(companhias, "codigo", codigo)

    if companhia == None:
        print("Companhia nao encontrada.")
        return

    nome = input("Novo nome: ").strip()
    pais = input("Novo pais: ").strip()

    if nome != "":
        companhia["nome"] = nome

    if pais != "":
        companhia["pais"] = pais

    print("Companhia alterada com sucesso.")


def alterar_estado_companhia():
    codigo = input("Codigo da companhia: ").strip().upper()
    companhia = procurar(companhias, "codigo", codigo)

    if companhia == None:
        print("Companhia nao encontrada.")
        return

    # IF: verifica se a companhia esta ativa ou inativa.
    if companhia["ativa"] == True:
        companhia["ativa"] = False
        print("Companhia desativada.")
    else:
        companhia["ativa"] = True
        print("Companhia ativada.")


def cadastrar_aeroporto():
    codigo = input("Codigo do aeroporto: ").strip().upper()

    if procurar(aeroportos, "codigo", codigo) != None:
        print("Este aeroporto ja existe.")
        return

    cidade = input("Cidade: ").strip()
    pais = input("Pais: ").strip()

    if codigo == "" or cidade == "" or pais == "":
        print("Todos os campos sao obrigatorios.")
        return

    aeroporto = {
        "codigo": codigo,
        "cidade": cidade,
        "pais": pais
    }

    aeroportos.append(aeroporto)
    print("Aeroporto cadastrado com sucesso.")


def menu_gestao():
    opcao = -1

    # WHILE: mantem o menu aberto ate escolher sair.
    while opcao != 0:
        print("\n--- GESTAO DA APLICACAO ---")
        print("1 - Cadastrar companhia")
        print("2 - Alterar companhia")
        print("3 - Ativar/desativar companhia")
        print("4 - Cadastrar aeroporto")
        print("0 - Voltar")

        opcao = ler_opcao("Opcao: ")

        if opcao == 1:
            cadastrar_companhia()
        elif opcao == 2:
            alterar_companhia()
        elif opcao == 3:
            alterar_estado_companhia()
        elif opcao == 4:
            cadastrar_aeroporto()
        elif opcao != 0:
            print("Opcao invalida.")

        if opcao != 0:
            voltar()


# ============================================================
# COMPANHIAS DE AVIACAO
# ============================================================

def cadastrar_voo():
    codigo = input("Codigo do voo: ").strip().upper()

    if procurar(voos, "codigo", codigo) != None:
        print("Este voo ja existe.")
        return

    codigo_companhia = input("Codigo da companhia: ").strip().upper()
    companhia = procurar(companhias, "codigo", codigo_companhia)

    if companhia == None or companhia["ativa"] == False:
        print("Companhia inexistente ou inativa.")
        return

    origem = input("Origem: ").strip().upper()
    destino = input("Destino: ").strip().upper()

    if procurar(aeroportos, "codigo", origem) == None:
        print("Aeroporto de origem inexistente.")
        return

    if procurar(aeroportos, "codigo", destino) == None:
        print("Aeroporto de destino inexistente.")
        return

    if origem == destino:
        print("Origem e destino nao podem ser iguais.")
        return

    voo = {
        "codigo": codigo,
        "companhia": codigo_companhia,
        "origem": origem,
        "destino": destino,
        "estado": "Ativo"
    }

    voos.append(voo)
    print("Voo registado com sucesso.")


def alterar_voo():
    codigo_companhia = input("Codigo da companhia: ").strip().upper()
    codigo_voo = input("Codigo do voo: ").strip().upper()

    voo = procurar(voos, "codigo", codigo_voo)

    if voo == None or voo["companhia"] != codigo_companhia:
        print("Voo nao encontrado para esta companhia.")
        return

    origem = input("Nova origem: ").strip().upper()
    destino = input("Novo destino: ").strip().upper()

    if procurar(aeroportos, "codigo", origem) == None:
        print("Aeroporto de origem inexistente.")
        return

    if procurar(aeroportos, "codigo", destino) == None:
        print("Aeroporto de destino inexistente.")
        return

    if origem == destino:
        print("Origem e destino nao podem ser iguais.")
        return

    voo["origem"] = origem
    voo["destino"] = destino

    print("Voo alterado com sucesso.")


def anular_voo():
    codigo_companhia = input("Codigo da companhia: ").strip().upper()
    codigo_voo = input("Codigo do voo: ").strip().upper()

    voo = procurar(voos, "codigo", codigo_voo)

    if voo == None or voo["companhia"] != codigo_companhia:
        print("Voo nao encontrado para esta companhia.")
        return

    # FOR: verifica se existem reservas associadas ao voo.
    for reserva in reservas:
        if reserva["voo"] == codigo_voo:
            print("Nao e possivel anular: o voo possui reservas.")
            return

    voo["estado"] = "Anulado"
    print("Voo anulado.")


def consultar_reservas_companhia():
    codigo = input("Codigo da companhia: ").strip().upper()

    if procurar(companhias, "codigo", codigo) == None:
        print("Companhia nao encontrada.")
        return

    encontrou = False

    for reserva in reservas:
        voo = procurar(voos, "codigo", reserva["voo"])

        if voo != None and voo["companhia"] == codigo:
            print("\nReserva:", reserva["codigo"])
            print("Passageiro:", reserva["passageiro"])
            print("Voo:", reserva["voo"])
            encontrou = True

    if encontrou == False:
        print("Esta companhia nao possui reservas.")


def menu_companhias():
    opcao = -1

    while opcao != 0:
        print("\n--- COMPANHIAS DE AVIACAO ---")
        print("1 - Cadastrar voo")
        print("2 - Alterar voo")
        print("3 - Anular voo")
        print("4 - Consultar reservas")
        print("0 - Voltar")

        opcao = ler_opcao("Opcao: ")

        if opcao == 1:
            cadastrar_voo()
        elif opcao == 2:
            alterar_voo()
        elif opcao == 3:
            anular_voo()
        elif opcao == 4:
            consultar_reservas_companhia()
        elif opcao != 0:
            print("Opcao invalida.")

        if opcao != 0:
            voltar()


# ============================================================
# PASSAGEIROS
# ============================================================

def cadastrar_passageiro():
    codigo = input("Codigo do passageiro: ").strip().upper()

    if procurar(passageiros, "codigo", codigo) != None:
        print("Este passageiro ja existe.")
        return

    nome = input("Nome: ").strip()

    if codigo == "" or nome == "":
        print("Todos os campos sao obrigatorios.")
        return

    passageiro = {
        "codigo": codigo,
        "nome": nome
    }

    passageiros.append(passageiro)
    print("Passageiro cadastrado com sucesso.")


def consultar_voos():
    encontrou = False

    for voo in voos:
        if voo["estado"] == "Ativo":
            print("\nCodigo:", voo["codigo"])
            print("Companhia:", voo["companhia"])
            print("Origem:", voo["origem"])
            print("Destino:", voo["destino"])
            print("Estado:", voo["estado"])
            encontrou = True

    if encontrou == False:
        print("Nao existem voos ativos.")


def comparar_voos():
    origem = input("Origem: ").strip().upper()
    destino = input("Destino: ").strip().upper()

    encontrou = False

    for voo in voos:
        if (voo["origem"] == origem and
                voo["destino"] == destino and
                voo["estado"] == "Ativo"):

            print("\nVoo:", voo["codigo"])
            print("Companhia:", voo["companhia"])
            encontrou = True

    if encontrou == False:
        print("Nao existem voos ativos para esta rota.")


def fazer_reserva():
    codigo = input("Codigo da reserva: ").strip().upper()

    if procurar(reservas, "codigo", codigo) != None:
        print("Esta reserva ja existe.")
        return

    codigo_passageiro = input("Codigo do passageiro: ").strip().upper()
    passageiro = procurar(passageiros, "codigo", codigo_passageiro)

    if passageiro == None:
        print("Passageiro nao encontrado.")
        return

    codigo_voo = input("Codigo do voo: ").strip().upper()
    voo = procurar(voos, "codigo", codigo_voo)

    if voo == None or voo["estado"] != "Ativo":
        print("Voo inexistente ou indisponivel.")
        return

    reserva = {
        "codigo": codigo,
        "passageiro": codigo_passageiro,
        "voo": codigo_voo
    }

    reservas.append(reserva)
    print("Reserva realizada com sucesso.")


def alterar_reserva():
    codigo_passageiro = input("Codigo do passageiro: ").strip().upper()
    codigo_reserva = input("Codigo da reserva: ").strip().upper()

    reserva = procurar(reservas, "codigo", codigo_reserva)

    if reserva == None or reserva["passageiro"] != codigo_passageiro:
        print("Reserva nao encontrada para este passageiro.")
        return

    novo_voo = input("Codigo do novo voo: ").strip().upper()
    voo = procurar(voos, "codigo", novo_voo)

    if voo == None or voo["estado"] != "Ativo":
        print("Voo inexistente ou indisponivel.")
        return

    reserva["voo"] = novo_voo
    print("Reserva alterada com sucesso.")


def anular_reserva():
    codigo_passageiro = input("Codigo do passageiro: ").strip().upper()
    codigo_reserva = input("Codigo da reserva: ").strip().upper()

    reserva = procurar(reservas, "codigo", codigo_reserva)

    if reserva == None or reserva["passageiro"] != codigo_passageiro:
        print("Reserva nao encontrada para este passageiro.")
        return

    # REMOVE: retira a reserva da lista.
    reservas.remove(reserva)
    print("Reserva anulada com sucesso.")


def menu_passageiros():
    opcao = -1

    while opcao != 0:
        print("\n--- PASSAGEIROS ---")
        print("1 - Cadastrar passageiro")
        print("2 - Consultar voos")
        print("3 - Comparar voos")
        print("4 - Fazer reserva")
        print("5 - Alterar reserva")
        print("6 - Anular reserva")
        print("0 - Voltar")

        opcao = ler_opcao("Opcao: ")

        if opcao == 1:
            cadastrar_passageiro()
        elif opcao == 2:
            consultar_voos()
        elif opcao == 3:
            comparar_voos()
        elif opcao == 4:
            fazer_reserva()
        elif opcao == 5:
            alterar_reserva()
        elif opcao == 6:
            anular_reserva()
        elif opcao != 0:
            print("Opcao invalida.")

        if opcao != 0:
            voltar()


# ============================================================
# MENU PRINCIPAL
# ============================================================

def menu_principal():
    opcao = -1

    while opcao != 0:
        print("\n================================")
        print(" SISTEMA DE RESERVAS DE AVIAO")
        print("================================")
        print("1 - Gestao da aplicacao")
        print("2 - Companhias de aviacao")
        print("3 - Passageiros")
        print("0 - Sair")

        opcao = ler_opcao("Escolha o seu perfil: ")

        if opcao == 1:
            menu_gestao()
        elif opcao == 2:
            menu_companhias()
        elif opcao == 3:
            menu_passageiros()
        elif opcao == 0:
            print("Programa encerrado.")
        else:
            print("Opcao invalida.")


# INICIO: chama a funcao que apresenta o menu principal.
menu_principal()