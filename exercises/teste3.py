#from exercises.teste02 import passageiro


companhias = {"TAP": {"pais": "Portugal", "ativa": True},
              "Iberia": {"pais": "Espanha", "ativa": True}}          
aeroportos = {"Lisboa": "Portugal", "Porto": "Portugal", "Madrid": "Espanha"}  
voos = {"TP1": {"companhia": "TAP", "origem": "Lisboa", "destino": "Madrid", "preco": 120.0},    # voo comum
        "TP2": {"companhia": "TAP", "origem": "Porto", "destino": "Lisboa", "preco": 60.0},      # sem reservas
        "IB1": {"companhia": "Iberia", "origem": "Lisboa", "destino": "Madrid", "preco": 99.0},  # voo comum
        "IB2": {"companhia": "Iberia", "origem": "Madrid", "destino": "Porto", "preco": 110.0}}
reservas = [["Ana", "TP1"], ["Ana", "IB2"], ["Rui", "TP1"]]  # Ana com 2 reservas; TP1 com 2 passageiros

#MENU PRINCIPA
while perfil != "0":
    perfil = input("\nPERFIL: 1-Gestão 2-Companhia 3-Passageiro 0-Sair: ")

    #PERFIL 1: GESTÃO
    if perfil == "1":
        op = ""
        while op:
         input("\nGESTÃO: 1-Inserir companhia 2-Alterar país 3-Ativar/desativar 4-Inserir aeroporto 0-Voltar: ")
        if op == "1":
                nome = input("Nome da companhia: ")
                if nome == "" or nome in companhias:
                    print("Nome vazio ou já existe.")
                else:
                    companhias[nome] = {"pais": input("País: "), "ativa": True}
        elif op == "2" or op == "3":
                print(companhias)
                nome = input("Companhia: ")
                if nome not in companhias:
                    print("Companhia não existe.")
                elif op == "2":
                    companhias[nome]["pais"] = input("Novo país: ")
                else:
                    companhias[nome]["ativa"] = not companhias[nome]["ativa"]  # inverte o estado
        elif op == "4":
                nome = input("Nome do aeroporto: ")
                if nome == "" or nome in aeroportos:
                    print("Nome vazio ou já existe.")
                else:
                    aeroportos[nome] = input("País: ")
        elif op != "0":
                print("Opção inválida.")

    #PERFIL 2 COMPANHIA
    elif perfil == "2":
        print(companhias)
        minha = input("Sua companhia: ")
        if minha not in companhias or not companhias[minha]["ativa"]:
            print("Companhia inexistente ou inativa.")
        else:
            op = ""
            while op != "0":
                op = input(f"\n{minha}: 1-Inserir voo 2-Alterar voo 3-Anular voo 4-Ver reservas 0-Voltar: ")
                if op == "1" or op == "2":
                    cod = input("Código do voo: ")
                    if op == "1" and cod in voos:
                        print("Esse código já existe.")
                    elif op == "2" and (cod not in voos or voos[cod]["companhia"] != minha):
                        print("Voo não existe nesta companhia.")
                    else:
                        print("Aeroportos:", list(aeroportos.keys()))
                        origem = input("Origem: ")
                        destino = input("Destino: ")
                        try:
                            preco = float(input("Preço: "))
                            # origem e destino têm de ser aeroportos existentes
                            if origem not in aeroportos or destino not in aeroportos or origem == destino or preco <= 0:
                                print("Dados inválidos.")
                            else:
                                voos[cod] = {"companhia": minha, "origem": origem, "destino": destino, "preco": preco}
                                print("Voo guardado.")
                        except ValueError:
                            print("Preço inválido.")
                elif op == "3":
                    cod = input("Código do voo: ")
                    if cod not in voos or voos[cod]["companhia"] != minha:
                        print("Voo não existe nesta companhia.")
                    else:
                        tem = False
                        for r in reservas:
                            if r[1] == cod:
                                tem = True
                        if tem:
                            print("O voo tem reservas, não pode ser anulado.")
                        else:
                            del voos[cod]
                            print("Voo anulado.")
                elif op == "4":
                    for r in reservas:
                        if voos[r[1]]["companhia"] == minha:
                            print(r[0], "->", r[1])
                elif op != "0":
                    print("Opção inválida.")

    #PERFIL 3: PASSAGEIRO 
    elif perfil == "3":
        nome = input("Seu nome: ")
        if nome == "":
            print("Nome vazio.")
        else:
            if nome not in passageiro:
                passageiro.append(nome)
            op = ""
            while op != "0":
                op = input(f"\n{nome}: 1-Ver voos 2-Comparar 3-Reservar 4-Alterar reserva 5-Anular reserva 0-Voltar: ")
                if op == "1" or op == "2":
                    if op == "2":
                        origem = input("Origem: ")
                        destino = input("Destino: ")
                    for cod in voos:
                        v = voos[cod]
                        # na opção 2 só mostra os voos com a mesma origem e destino
                        if op == "1" or (v["origem"] == origem and v["destino"] == destino):
                            print(cod, v["companhia"], v["origem"], "->", v["destino"], v["preco"], "€")
                elif op == "3" or op == "4" or op == "5":
                    antigo = ""
                    if op != "3":
                        print("Suas reservas:")
                        for r in reservas:
                            if r[0] == nome:
                                print(r[1])
                        antigo = input("Código da reserva: ")
                    if op != "3" and [nome, antigo] not in reservas:
                        print("Reserva inexistente.")
                    elif op == "5":
                        reservas.remove([nome, antigo])
                        print("Reserva anulada.")
                    else:
                        cod = input("Código do voo: ")
                        if cod not in voos or not companhias[voos[cod]["companhia"]]["ativa"]:
                            print("Voo inexistente ou companhia inativa.")
                        elif [nome, cod] in reservas:
                            print("Você já tem essa reserva.")
                        else:
                            if op == "4":
                                reservas.remove([nome, antigo])   # alterar = trocar a reserva antiga pela nova
                            reservas.append([nome, cod])
                            print("Reserva guardada.")
                elif op != "0":
                    print("Opção inválida.")

    elif perfil != "0":
        print("Opção inválida.")

print("Programa finalizado.")##



# No menu principal, digitar 1.

# OPCAO 1 - CADASTRAR COMPANHIA
# Codigo: TP
# Nome: TAP Air Portugal
# Pais: Portugal

# Repetir o cadastro:
# Codigo: LA
# Nome: LATAM Airlines
# Pais: Brasil

# Testar duplicacao:
# Tentar cadastrar novamente o codigo TP.
# Resultado esperado: "Esta companhia ja existe."

# OPCAO 2 - ALTERAR COMPANHIA
# Codigo: TP
# Novo nome: TAP Portugal
# Novo pais: Portugal
# Resultado esperado: "Companhia alterada com sucesso."

# OPCAO 3 - ATIVAR/DESATIVAR COMPANHIA
# Codigo: LA
# Resultado esperado: "Companhia desativada."
# Repetir com LA.
# Resultado esperado: "Companhia ativada."

# OPCAO 4 - CADASTRAR AEROPORTO
# Primeiro aeroporto:
# Codigo: LIS
# Cidade: Lisboa
# Pais: Portugal

# Segundo aeroporto:
# Codigo: OPO
# Cidade: Porto
# Pais: Portugal

# Terceiro aeroporto:
# Codigo: GRU
# Cidade: Sao Paulo
# Pais: Brasil

# Testar duplicacao:
# Tentar cadastrar novamente o codigo LIS.
# Resultado esperado: "Este aeroporto ja existe."

# Digitar 0 para voltar ao menu principal.

# No menu principal, digitar 2.

# OPCAO 1 - CADASTRAR VOO

# Primeiro voo:
# Codigo: V001
# Companhia: TP
# Origem: LIS
# Destino: GRU

# Segundo voo:
# Codigo: V002
# Companhia: TP
# Origem: LIS
# Destino: OPO

# Terceiro voo:
# Codigo: V003
# Companhia: LA
# Origem: LIS
# Destino: GRU

# Quarto voo:
# Codigo: V004
# Companhia: LA
# Origem: GRU
# Destino: LIS

# Testar aeroporto inexistente:
# Codigo: V005
# Companhia: TP
# Origem: XX
# Destino: GRU
# Resultado esperado: "Aeroporto de origem inexistente."

# OPCAO 2 - ALTERAR VOO
# Companhia: TP
# Voo: V002
# Nova origem: LIS
# Novo destino: GRU
# Resultado esperado: "Voo alterado com sucesso."

# OPCAO 3 - ANULAR VOO
# Companhia: TP
# Voo: V002
# Resultado esperado: "Voo anulado."
# O voo nao possui reservas, portanto pode ser anulado.

# OPCAO 4 - CONSULTAR RESERVAS
# Companhia: TP
# Resultado esperado: "Esta companhia nao possui reservas."
# Repetir com a companhia LA.
# Resultado esperado: "Esta companhia nao possui reservas."

# Digitar 0 para voltar ao menu principal.


# No menu principal, digitar 3.

# OPCAO 1 - CADASTRAR PASSAGEIRO

# Primeiro passageiro:
# Codigo: P001
# Nome: Ana Silva

# Segundo passageiro:
# Codigo: P002
# Nome: Bruno Santos

# Testar duplicacao:
# Tentar cadastrar novamente o codigo P001.
# Resultado esperado: "Este passageiro ja existe."

# OPCAO 2 - CONSULTAR VOOS
# Resultado esperado:
# Apresentar os voos ativos V001, V003 e V004.
# O voo V002 deve estar anulado e nao deve aparecer.

# OPCAO 3 - COMPARAR VOOS
# Origem: LIS
# Destino: GRU
# Resultado esperado:
# Apresentar V001 da companhia TP.
# Apresentar V003 da companhia LA.
# Os dois voos possuem a mesma rota.

# OPCAO 4 - FAZER RESERVA

# Primeira reserva:
# Codigo: R001
# Passageiro: P001
# Voo: V001

# Segunda reserva:
# Codigo: R002
# Passageiro: P001
# Voo: V003

# Terceira reserva:
# Codigo: R003
# Passageiro: P002
# Voo: V001

# Quarta reserva para testar cancelamento:
# Codigo: R004
# Passageiro: P002
# Voo: V004

# Resultado esperado:
# Todas as reservas devem ser realizadas com sucesso.

# OPCAO 5 - ALTERAR RESERVA
# Passageiro: P001
# Reserva: R002
# Novo voo: V004
# Resultado esperado: "Reserva alterada com sucesso."

# Voltar a alterar a mesma reserva:
# Passageiro: P001
# Reserva: R002
# Novo voo: V003
# Resultado esperado: "Reserva alterada com sucesso."
# Assim, mantemos a rota e as reservas originais para os testes seguintes.

# OPCAO 6 - ANULAR RESERVA
# Passageiro: P002
# Reserva: R004
# Resultado esperado: "Reserva anulada com sucesso."

# Voltar ao menu principal e digitar 2.

# OPCAO 4 - CONSULTAR RESERVAS

# Consultar a companhia TP.
# Resultado esperado:
# R001 - Passageiro P001 - Voo V001
# R003 - Passageiro P002 - Voo V001

# Consultar a companhia LA.
# Resultado esperado:
# R002 - Passageiro P001 - Voo V003


# OPCAO 3 - ANULAR VOO

# Companhia: TP
# Voo: V001
# Resultado esperado:
# "Nao e possivel anular: o voo possui reservas."

# O voo nao deve ser anulado porque possui reservas.

#fim

# Voltar ao menu principal.
# Digitar 0 para sair.
# Resultado esperado: "Programa encerrado."





#verificacao 2 parte 

# Teste 2

# TESTE 1 - CADASTRAR OS DADOS PARA TESTAR A PERSISTENCIA

# Executar o arquivo ex08.py.
# Se os dados do Teste 1 ja estiverem guardados,
# nao e necessario cadastrar novamente.

# No menu principal, digitar 1.

# OPCAO 1 - CADASTRAR COMPANHIA

# Primeira companhia:
# Codigo: TP
# Nome: TAP Portugal
# Pais: Portugal

# Segunda companhia:
# Codigo: LA
# Nome: LATAM Airlines
# Pais: Brasil

# OPCAO 4 - CADASTRAR AEROPORTO

# Primeiro aeroporto:
# Codigo: LIS
# Cidade: Lisboa
# Pais: Portugal

# Segundo aeroporto:
# Codigo: OPO
# Cidade: Porto
# Pais: Portugal

# Terceiro aeroporto:
# Codigo: GRU
# Cidade: Sao Paulo
# Pais: Brasil

# Digitar 0 para voltar ao menu principal.

# No menu principal, digitar 2.

# OPCAO 1 - CADASTRAR VOO

# Primeiro voo:
# Codigo: V001
# Companhia: TP
# Origem: LIS
# Destino: GRU

# Segundo voo:
# Codigo: V002
# Companhia: TP
# Origem: LIS
# Destino: OPO

# Terceiro voo:
# Codigo: V003
# Companhia: LA
# Origem: LIS
# Destino: GRU

# Quarto voo:
# Codigo: V004
# Companhia: LA
# Origem: GRU
# Destino: LIS

# Digitar 0 para voltar ao menu principal.

# No menu principal, digitar 3.

# OPCAO 1 - CADASTRAR PASSAGEIRO

# Primeiro passageiro:
# Codigo: P001
# Nome: Ana Silva

# Segundo passageiro:
# Codigo: P002
# Nome: Bruno Santos

# OPCAO 4 - FAZER RESERVA

# Primeira reserva:
# Codigo: R001
# Passageiro: P001
# Voo: V001

# Segunda reserva:
# Codigo: R002
# Passageiro: P001
# Voo: V003

# Terceira reserva:
# Codigo: R003
# Passageiro: P002
# Voo: V001

# Digitar 0 para voltar ao menu principal.


# TESTE 2 - GUARDAR OS DADOS AO ENCERRAR

# No menu principal, digitar 0.

# Resultado esperado:
# "Programa encerrado."

# Verificar a existencia da pasta dados.
# Abrir o arquivo reservas.json dentro da pasta dados.

# Resultado esperado:
# O arquivo deve conter as cinco listas:
# companhias
# aeroportos
# voos
# passageiros
# reservas

# Verificar se foram guardados:
# 2 companhias.
# 3 aeroportos.
# 4 voos.
# 2 passageiros.
# 3 reservas.


# TESTE 3 - RECUPERAR OS DADOS

# Executar novamente o arquivo ex08.py.

# No menu principal, digitar 3.

# OPCAO 2 - CONSULTAR VOOS

# Resultado esperado:
# Apresentar os voos V001, V002, V003 e V004.
# Se V002 ja foi anulado no Teste 1, nao deve aparecer.
# Os voos devem estar disponiveis sem novo cadastro.

# OPCAO 3 - COMPARAR VOOS

# Origem: LIS
# Destino: GRU

# Resultado esperado:
# Apresentar V001 da companhia TP.
# Apresentar V003 da companhia LA.

# Digitar 0 para voltar ao menu principal.

# No menu principal, digitar 2.

# OPCAO 4 - CONSULTAR RESERVAS

# Companhia: TP

# Resultado esperado:
# R001 - Passageiro P001 - Voo V001
# R003 - Passageiro P002 - Voo V001

# Repetir com a companhia LA.

# Resultado esperado:
# R002 - Passageiro P001 - Voo V003

# Digitar 0 para voltar ao menu principal.


# TESTE 4 - GUARDAR ALTERACOES NOS DADOS

# No menu principal, digitar 1.

# OPCAO 2 - ALTERAR COMPANHIA

# Codigo: TP
# Novo nome: TAP Air Portugal
# Novo pais: Portugal

# Resultado esperado:
# "Companhia alterada com sucesso."

# OPCAO 3 - ATIVAR/DESATIVAR COMPANHIA

# Codigo: LA

# Resultado esperado:
# "Companhia desativada."

# Digitar 0 para voltar ao menu principal.

# No menu principal, digitar 2.

# OPCAO 3 - ANULAR VOO

# Companhia: TP
# Voo: V002

# Resultado esperado:
# "Voo anulado."

# Digitar 0 para voltar ao menu principal.

# No menu principal, digitar 3.

# OPCAO 5 - ALTERAR RESERVA

# Passageiro: P001
# Reserva: R002
# Novo voo: V004

# Resultado esperado:
# "Reserva alterada com sucesso."

# OPCAO 6 - ANULAR RESERVA

# Passageiro: P002
# Reserva: R003

# Resultado esperado:
# "Reserva anulada com sucesso."

# Digitar 0 para voltar ao menu principal.
# Digitar 0 para sair.

# Abrir o arquivo dados/reservas.json.

# Resultado esperado:
# A companhia TP deve ter o nome TAP Air Portugal.
# A companhia LA deve ter ativa igual a false.
# O voo V002 deve ter o estado Anulado.
# A reserva R002 deve estar associada ao voo V004.
# A reserva R003 nao deve existir no arquivo.


# TESTE 5 - RECUPERAR OS DADOS ALTERADOS

# Executar novamente o arquivo ex08.py.

# No menu principal, digitar 1.

# OPCAO 3 - ATIVAR/DESATIVAR COMPANHIA

# Codigo: LA

# Resultado esperado:
# "Companhia ativada."
# A companhia estava desativada na utilizacao anterior.

# Digitar 0 para voltar ao menu principal.

# No menu principal, digitar 3.

# OPCAO 2 - CONSULTAR VOOS

# Resultado esperado:
# Apresentar os voos V001, V003 e V004.
# O voo V002 nao deve aparecer.

# Digitar 0 para voltar ao menu principal.

# No menu principal, digitar 2.

# OPCAO 4 - CONSULTAR RESERVAS

# Companhia: TP

# Resultado esperado:
# R001 - Passageiro P001 - Voo V001
# A reserva R003 nao deve aparecer.

# Repetir com a companhia LA.

# Resultado esperado:
# R002 - Passageiro P001 - Voo V004

# Digitar 0 para voltar ao menu principal.
# Digitar 0 para sair.


# TESTE 6 - TRATAMENTO DE ERRO NA LEITURA

# Com o programa encerrado, fazer uma copia do arquivo
# dados/reservas.json para nao perder os dados.

# Abrir o arquivo reservas.json.
# Apagar temporariamente o seu conteudo.
# Guardar o arquivo vazio.

# Executar o arquivo ex08.py.

# Resultado esperado:
# Apresentar uma mensagem iniciada por:
# "Erro ao carregar os dados:"
# O programa nao deve apresentar o menu principal.

# Restaurar o arquivo reservas.json com os dados originais.
# Executar novamente o programa.

# Resultado esperado:
# O programa deve iniciar normalmente.

# Digitar 0 para sair.


# TESTE 7 - TRATAMENTO DE ERRO NA ESCRITA

# Com o programa encerrado, alterar temporariamente
# o nome da pasta dados para dados_backup.

# Criar um arquivo com o nome dados no diretorio
# de trabalho, no lugar da pasta.

# Executar o arquivo ex08.py.

# No menu principal, digitar 0.

# Resultado esperado:
# Apresentar uma mensagem iniciada por:
# "Erro ao guardar os dados:"
# Apresentar "Programa encerrado."
# O programa nao deve apresentar um erro sem tratamento.

# Apagar o arquivo temporario com o nome dados.
# Alterar o nome da pasta dados_backup para dados.

# Executar novamente o programa.

# Resultado esperado:
# Os dados originais devem ser recuperados normalmente.

# Digitar 0 para sair.


