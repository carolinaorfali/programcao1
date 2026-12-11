# SISTEMA DE RESERVAS DE VIAGENS DE AVIAO PARTE 1 

# LISTAS que vao armazenar os dados 
companhias = []  
aeroportos = [] 
voos = [] 
passageiros = [] 
reservas = []  

# Persistencia dos dados em arquivo JSON
import json
from pathlib import Path


def carregar_dados():
    """Recupera os dados guardados na utilizacao anterior."""
    try:
        if Path("./dados/reservas.json").is_file():
            with open("./dados/reservas.json", "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            for companhia in dados["companhias"]:
                companhias.append(companhia)
            for aeroporto in dados["aeroportos"]:
                aeroportos.append(aeroporto)
            for voo in dados["voos"]:
                voos.append(voo)
            for passageiro in dados["passageiros"]:
                passageiros.append(passageiro)
            for reserva in dados["reservas"]:
                reservas.append(reserva)
        return True
    except Exception as ex:
        print(f"Erro ao carregar os dados: {ex}")
        return False


def guardar_dados():
    """Guarda as cinco listas da aplicacao em um arquivo JSON."""
    dados = {
        "companhias": companhias,
        "aeroportos": aeroportos,
        "voos": voos,
        "passageiros": passageiros,
        "reservas": reservas
    }

    try:
        # Cria a pasta dados caso ainda nao exista.
        Path("./dados").mkdir(parents=True, exist_ok=True)
        with open("./dados/reservas.json", "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4)
    except Exception as ex:
        print(f"Erro ao guardar os dados: {ex}")


# FUNCOES DE APOIO
# usando o def que define uma funcao que pode ser chamada em diferentes partes do programa
#nosso menu tera muitas funcoes entao crio o ler opcoes para acessar os outros menus 
def ler_opcao(mensagem):  
    try:  
        return int(input(mensagem))  
    except ValueError: 
        print("Digite uma opcao numerica.")  
        return -1  
    #vamos receber a opcao escolhid pelo usuario que vai ser transformada em numero inteiro 
    #que devolve ao menun , mas se o a resposta nao for numero o try e o except nao deixa seguir e 
    #e retorna o -1 para indicar uma opcao invalida

def procurar(lista, chave, valor): 
    for elemento in lista: 
        if elemento[chave] == valor: 
            return elemento  
    return None  
#essa funcao vai procurar um registro dentro da lista, usando a chave e o valor como referencia 
#se percorrer a lista inteira e não encontrarreturn None indica que o registro não existe


def voltar(): 
    input("\nPressione ENTER para continuar...")  
    #aguarda que o utilizador pressione enter 

# GESTAO DA APLICACAO

#definindo a funcao responsavel pelo cadastro de companhias
def cadastrar_companhia():  
    codigo = input("Codigo da companhia: ").strip() 
     #recebe o codigo e retira espacos no inicio e no fim com o strip 
     
    if procurar(companhias, "codigo", codigo) != None:  # verifica se ja existe uma companhia com esse codigo
        print("Esta companhia ja existe.")  
        return  #encerra a funcao para evitar um cadastro repetido

    nome = input("Nome: ").strip()  #recebe o nome da companhia, e retiraa o espaco
    pais = input("Pais: ").strip()  # o mesmo mas com o pais

    if nome == "" or pais == "" or codigo == "":  #se o nome ou o pais for == ou seja diferente de vazio responde :
        print("Todos os campos sao obrigatorios.") 
        return  #o return sempre voltaa e encerra a funcao se houver algum campo vazio

    # DICIONARIO das companhias vai organiza os dados da utilizando chaves e valores
    companhia = {  
        "codigo": codigo,  #registra i codigo da companhia 
        "nome": nome,  # idem com nome
        "pais": pais,  # idem com pais
        "ativa": True  #indicamosque a companhia inicia com o estado ativo
    }  
    companhias.append(companhia)  #acrescenta o dicionario a lista de companhia
    print("Companhia cadastrada com sucesso.")  #coonfirma pro ultilizador que o cadastro foi realizado


def alterar_companhia():  #inicia a funcao de alteracao das companhias 
    codigo = input("Codigo da companhia: ").strip()  #recebe o codigo da companhia que sera alterada, sem espaco
    companhia = procurar(companhias, "codigo", codigo)  #procura a companhia pelo codigo que o ultilizador adicionou 

    if companhia == None:  #vverifica se a funcao de procura nao encontrou a companhia
        print("Companhia nao encontrada.")
        return  #ncerra a funcao porque nao tem companhia para alterar

    nome = input("Novo nome: ").strip() 
    pais = input("Novo pais: ").strip()  #recebe o novo pais e nome da companhia

    if nome != "":  #  sefoi digitado um novo nome
        companhia["nome"] = nome  #atualiza o nome no dicionario da companhia

    if pais != "":  #verifica se foi digitado um novo pais
        companhia["pais"] = pais  

    print("Companhia alterada com sucesso.")  #confirma a alteracao dos dados


# essa def vai definir a funcao que ativa ou desativa uma companhia
def alterar_estado_companhia():  #inicia a funcao de alteracao do estado
    codigo = input("Codigo da companhia: ").strip()  #recebe o codigo da companhia
    companhia = procurar(companhias, "codigo", codigo)  #procura a companhia na lista

    if companhia == None:  #verifica se a companhia nao foi encontrada.
        print("Companhia nao encontrada.")  #apresenta uma mensagem de erro
        return 

    if companhia["ativa"] == True:  # Verifica se a companhia esta atualmente ativa
        companhia["ativa"] = False  # altera o estado da companhia para inativa
        print("Companhia desativada.") 
    else:  #executa este bloco quando a companhia nao esta ativa
        companhia["ativa"] = True  # altera o estado da companhia para ativa
        print("Companhia ativada.")  



def cadastrar_aeroporto(): 
    codigo = input("Codigo do aeroporto: ").strip() 

    if procurar(aeroportos, "codigo", codigo) != None:  # Verifica se o aeroporto ja esta cadastrado para nao ter codigo repetido
        print("Este aeroporto ja existe.")  #informa que o codigo esta repetido
        return  #encerra a funcao para impedir duplicacao.

    cidade = input("Cidade: ").strip()  
    pais = input("Pais: ").strip() 

    if codigo == "" or cidade == "" or pais == "":  #Verifica se algum dos campos esta vazio
        print("Todos os campos sao obrigatorios.")  
        return  

    aeroporto = {  # Criar um dicionario para guardar os dados do aeroporto
        "codigo": codigo,  
        "cidade": cidade, 
        "pais": pais}  

    aeroportos.append(aeroporto)  # Acrescenta o aeroporto a lista de aeroportos
    print("Aeroporto cadastrado com sucesso.") 


def menu_gestao():  # Inicia a funcao 
    opcao = -1  #define um valor inicial para permitir a entrada no ciclo

    while opcao != 0:  #repete o menu enquanto o utilizador nao escolher zero
        print("\nGESTAO DA APLICACAO")  # Apresenta o titulo do menu e as opcoes
        print("1 - Cadastrar companhia") 
        print("2 - Alterar companhia") 
        print("3 - Ativar/desativar companhia") 
        print("4 - Cadastrar aeroporto")  
        print("0 - Voltar")

        opcao = ler_opcao("Opcao: ")  #recebe a opcao escolhida pelo utilizador e registra na variavel opcao

        if opcao == 1:  # Verifica se foi escolhida a primeira opcao.
            cadastrar_companhia()  # chama a funcao de cadastro de companhia
        elif opcao == 2:  # Verifica se foi escolhida a segunda opcao
            alterar_companhia()  # Chama a funcao de alteracao de companhia
        elif opcao == 3:  # Verifica se foi escolhida a terceira opcao
            alterar_estado_companhia()  # Chama a funcao de ativacao ou dsativacao
        elif opcao == 4:  # Verifica se foi escolhida a quarta opcao
            cadastrar_aeroporto()  # Chama a funcao de cadastro de aeroporto
        elif opcao != 0:  # Verifica se foi digitada uma opcao diferente das disponivei
            print("Opcao invalida.")  # Informa que a opcao nao existe

        if opcao != 0:  #verifica se o utilizador ainda nao escolheu voltar
            voltar()  #aguarda ENTER antes de apresentar novamente o menu

# COMPANHIAS DE AVIACAO


def cadastrar_voo(): 
    codigo = input("Codigo do voo: ").strip()  #recebe o codigo do voo

    if procurar(voos, "codigo", codigo) != None:  #verifica se o codigo ja esta utilizado
        print("Este voo ja existe.")  
        return  #Encerra a funcao para evitar duplicado

    codigo_companhia = input("Codigo da companhia: ").strip()  #recebe o codigo da companhia responsavel
    companhia = procurar(companhias, "codigo", codigo_companhia)  #procura a companhia pelo codigo

    if companhia == None or companhia["ativa"] == False:  #verifica se a companhia nao existe ou esta inativa
        print("Companhia inexistente ou inativa.")  
        return  #encerra a funcao sem criar o voo

    origem = input("Origem: ").strip()  #recebe o codigo do aeroporto de origem
    destino = input("Destino: ").strip()  #recebe o codigo do aeroporto de destino

    if procurar(aeroportos, "codigo", origem) == None:  #verifica se o aeroporto de origem esta cadastrado.
        print("Aeroporto de origem inexistente.")  
        return  #encerra a funcao porque a origem e invalida

    if procurar(aeroportos, "codigo", destino) == None:  #verifica se o aeroporto de destino esta cadastrado.
        print("Aeroporto de destino inexistente.")  
        return  # Encerra a funcao porque o destino e invalido

    if origem == destino:  #verifica se a origem e o destino sao iguais
        print("Origem e destino nao podem ser iguais.")  #informa que a rota nao e valida
        return  # Encerra a funcao sem cadastrar o voo

    voo = {  # Cria um dicionario para guardar os dados do voo.
        "codigo": codigo,  
        "companhia": codigo_companhia,  
        "origem": origem,  
        "destino": destino,  
        "estado": "Ativo"  
    }  

    voos.append(voo)  # Acrescenta o voo a lista de voos
    print("Voo registado com sucesso.")  #confirma o cadastro do voo


# define a funcao que altera os dados de um voo.
def alterar_voo():  # Inicia a funcao
    codigo_companhia = input("Codigo da companhia: ").strip()  
    codigo_voo = input("Codigo do voo: ").strip()  #recebe o codigo do voo que sera alterado

    voo = procurar(voos, "codigo", codigo_voo)  # procura o voo na lista

    if voo == None or voo["companhia"] != codigo_companhia:  #verifica se o voo nao existe ou pertence a outra companhia
        print("Voo nao encontrado para esta companhia.")  
        return  # Encerra a funcao sem alterar o voo.

    origem = input("Nova origem: ").strip()  #recebe o novo aeroporto de origem
    destino = input("Novo destino: ").strip()  #recebe o novo aeroporto de destino

    if procurar(aeroportos, "codigo", origem) == None:  #verifica se a nova origem existe.
        print("Aeroporto de origem inexistente.")  #informa que a origem nao esta cadastrada
        return  #encerra a funcao sem alterar o voo

    if procurar(aeroportos, "codigo", destino) == None:  #verifica se o novo destino existe
        print("Aeroporto de destino inexistente.") 
        return  # Encerra a funcao sem alterar o voo

    if origem == destino:  #verifica se a nova origem e igual ao novo destino
        print("Origem e destino nao podem ser iguais.")  #informa que a rota nao e valida
        return  # Encerra a funcao sem alterar o voo.

    voo["origem"] = origem  # Atualiza o aeroporto de origem no dicionario.
    voo["destino"] = destino  # Atualiza o aeroporto de destino no dicionario.

    print("Voo alterado com sucesso.")  # Confirma a alteracao do voo.


#define a funcao que permite anular um voo.
def anular_voo():  # Inicia 
    codigo_companhia = input("Codigo da companhia: ").strip()  
    codigo_voo = input("Codigo do voo: ").strip()  # Recebe o codigo do voo que sera anulado

    voo = procurar(voos, "codigo", codigo_voo)  #procura o voo pelo codigo 

    if voo == None or voo["companhia"] != codigo_companhia:  #verifica se o voo existe e pertence a companhia indicada
        print("Voo nao encontrado para esta companhia.") 
        return  #encerra a funcao sem anular o voo

    for reserva in reservas:  
        if reserva["voo"] == codigo_voo:  # Verifica se alguma reserva pertence ao voo indicado.
            print("Nao e possivel anular: o voo possui reservas.") 
            return  # Encerra a funcao para proteger as reservas existentes

    voo["estado"] = "Anulado"  # Altera o estado do voo para anulado
    print("Voo anulado.") 


# funcao para consultar reservas de uma companhia.
def consultar_reservas_companhia():  # Inicia a consulta das reservas.
    codigo = input("Codigo da companhia: ").strip()  # Recebe o codigo da companhia.
    
    if procurar(companhias, "codigo", codigo) == None:  # Verifica se a companhia existe
        print("Companhia nao encontrada.")  #informa que a companhia nao esta cadastrada
        return  #encerra a funcao se a companhia nao existir

    encontrou = False  #cria uma variavel para controlar se alguma reserva foi encontrada

    for reserva in reservas:  #percorre todas as reservas cadastradas
        voo = procurar(voos, "codigo", reserva["voo"])  #procura o voo associado a reserva

        if voo != None and voo["companhia"] == codigo:  # Verifica se o voo pertence a companhia consultada
            print("\nReserva:", reserva["codigo"])  #apresenta o codigo da reserva.
            print("Passageiro:", reserva["passageiro"])  #apresenta o codigo do passageiro
            print("Voo:", reserva["voo"])  # Apresenta o codigo do voo
            encontrou = True  # Regista que foi encontrada pelo menos uma reserva

    if encontrou == False:  # Verifica se nenhuma reserva foi encontrada.
        print("Esta companhia nao possui reservas.")  # Informa que nao existem reservas para a companhia.


# cria o menu das companhias de aviacao.
def menu_companhias():  # Inicia a funcao 
    opcao = -1  # Define o valor inicial da opcao

    while opcao != 0:  # Mantem o menu ativo enquanto a opcao for diferente de zero.
        print("\nCOMPANHIAS DE AVIACAO")  #apresenta o titulo do menu
        print("1 - Cadastrar voo") 
        print("2 - Alterar voo") 
        print("3 - Anular voo") 
        print("4 - Consultar reservas") 
        print("0 - Voltar") 

        opcao = ler_opcao("Opcao: ")  #recebe a opcao escolhida pelo utilizador

        if opcao == 1:  # Verifica se foi escolhida a opcao um
            cadastrar_voo()  #Chama a funcao de cadastro de voo
        elif opcao == 2:  # Verifica se foi escolhida a opcao dois
            alterar_voo()  #Chama a funcao de alteracao de voo
        elif opcao == 3:  # Verifica se foi escolhida a opcao tres
            anular_voo()  #Chama a funcao de anulacao de voo
        elif opcao == 4:  # Verifica se foi escolhida a opcao quatro
            consultar_reservas_companhia()  #Chama a funcao de consulta de reservas
        elif opcao != 0:  # Verifica se foi digitada uma opcao que nao existe
            print("Opcao invalida.") 

        if opcao != 0:  # Verifica se o utilizador ainda esta no menu.
            voltar()  # Aguarda ENTER antes de apresentar novamente as opcoes

# PASSAGEIROS

# define a funcao de cadastro de passageiros
def cadastrar_passageiro():  # Inicia 
    codigo = input("Codigo do passageiro: ").strip()  #ecebe o codigo do passageiro

    if procurar(passageiros, "codigo", codigo) != None:  #Verifica se o passageiro ja esta cadastrado.
        print("Este passageiro ja existe.")  
        return  # Encerra a funcao para evitar duplicacao

    nome = input("Nome: ").strip()  #recebe o nome do passageiro

    if codigo == "" or nome == "":  #Verifica se o codigo ou o nome ficaram vazios
        print("Todos os campos sao obrigatorios.")  #informa que os campos precisam ser preenchidos
        return  #encerra a funcao se existir um campo vazio

    passageiro = {  #cria um dicionario para guardar os dados do passageiro
        "codigo": codigo,  # Guarda o codigo do passageiro
        "nome": nome  # Guarda o nome do passageiro
    }  

    passageiros.append(passageiro)  # Acrescenta o passageiro a lista
    print("Passageiro cadastrado com sucesso.")  # Confirma o cadastro


#define a funcao para consultar os voos ativos
def consultar_voos():  # Completa a declaracao da funcao de consulta de voos
    encontrou = False  # Cria uma variavel para verificar se existe algum voo ativo

    for voo in voos:  # Percorre todos os voos cadastrados
        if voo["estado"] == "Ativo":  # Verifica se o estado do voo e ativo
            print("\nCodigo:", voo["codigo"])  # Apresenta o codigo do voo
            print("Companhia:", voo["companhia"])  #apresenta a companhia responsavel
            print("Origem:", voo["origem"])  #Apresenta o aeroporto de origem
            print("Destino:", voo["destino"])  #Apresenta o aeroporto de destino
            print("Estado:", voo["estado"])  #Apresenta o estado do voo
            encontrou = True  # Indica que foi encontrado um voo ativo

    if encontrou == False:  # Verifica se nao foi encontrado nenhum voo ativo
        print("Nao existem voos ativos.")  # Informa que nao existem voos disponiveis


#  define a funcao para comparar voos com a mesma rota
def comparar_voos():  # Inicia a funcao de comparacao
    origem = input("Origem: ").strip()  # Recebe o codigo do aeroporto de origem
    destino = input("Destino: ").strip()  # Recebe o codigo do aeroporto de destino

    encontrou = False  #cria uma variavel para controlar se algum voo foi encontrado

    for voo in voos:  # Percorre os voos cadastrados.
        if voo["origem"] == origem and voo["destino"] == destino and voo["estado"] == "Ativo":  #verifica a mesma rota e o estado ativo
            print("\nVoo:", voo["codigo"])  #apresenta o codigo do voo encontrado
            print("Companhia:", voo["companhia"])  # Apresenta a companhia do voo
            encontrou = True  # Indica que foi encontrado um voo para a rota

    if encontrou == False:  #verifica se nao foi encontrado nenhum voo para a rota
        print("Nao existem voos ativos para esta rota.")  #informa que nao ha opcoes para comparar


#define a funcao que permite fazer uma reserva
def fazer_reserva():  
    codigo = input("Codigo da reserva: ").strip() 

    if procurar(reservas, "codigo", codigo) != None:  # Verifica se o codigo da reserva ja existe
        print("Esta reserva ja existe.")
        return  # Encerra a funcao para impedir duplicacao

    codigo_passageiro = input("Codigo do passageiro: ").strip()  # Recebe o codigo do passageiro
    passageiro = procurar(passageiros, "codigo", codigo_passageiro)  #procura o passageiro na lista

    if passageiro == None:  #verifica se o passageiro nao foi encontrado
        print("Passageiro nao encontrado.")  #informa que o passageiro nao esta cadastrado
        return  #encerra a funcao porque nao existe passageiro valido

    codigo_voo = input("Codigo do voo: ").strip()  #recebe o codigo do voo pretendido
    voo = procurar(voos, "codigo", codigo_voo)  # Procura o voo na lista

    if voo == None or voo["estado"] != "Ativo":  # Verifica se o voo nao existe ou nao esta ativo
        print("Voo inexistente ou indisponivel.")  
        return  # Encerra a funcao sem criar a reserva

    reserva = {  #cria um dicionario para representar a reserva.
        "codigo": codigo,  #guarda o codigo da reserva
        "passageiro": codigo_passageiro,  #guarda o passageiro associado
        "voo": codigo_voo  #guarda o voo associado.
    } 

    reservas.append(reserva)  #acrescenta a reserva a lista de reservas
    print("Reserva realizada com sucesso.")  #confirma que a reserva foi criada


#define a funcao que permite alterar uma reserva
def alterar_reserva():  #inicia a funcao de alteracao
    codigo_passageiro = input("Codigo do passageiro: ").strip()  # Recebe o codigo do passageiro
    codigo_reserva = input("Codigo da reserva: ").strip()  #recebe o codigo da reserva que sera alterada

    reserva = procurar(reservas, "codigo", codigo_reserva)  #procura a reserva pelo codigo.

    if reserva == None or reserva["passageiro"] != codigo_passageiro:  #verifica se a reserva existe e pertence ao passageiro
        print("Reserva nao encontrada para este passageiro.")  
        return  # Encerra a funcao sem alterar a reserva

    novo_voo = input("Codigo do novo voo: ").strip()  # Recebe o codigo do novo voo
    voo = procurar(voos, "codigo", novo_voo)  # Procura o novo voo na lista

    if voo == None or voo["estado"] != "Ativo":  #verifica se o novo voo existe e esta ativo
        print("Voo inexistente ou indisponivel.")  #informa que o novo voo nao pode ser utilizado
        return  #encerra a funcao sem alterar a reserva

    reserva["voo"] = novo_voo  #substitui o voo antigo pelo novo voo
    print("Reserva alterada com sucesso.")  #Confirma a alteracao


#define a funcao que permite anular uma reserva
def anular_reserva():  #inicia a funcao de anulacao
    codigo_passageiro = input("Codigo do passageiro: ").strip()  #recebe o codigo do passageiro
    codigo_reserva = input("Codigo da reserva: ").strip()  #recebe o codigo da reserva

    reserva = procurar(reservas, "codigo", codigo_reserva)  #procura a reserva na lista

    if reserva == None or reserva["passageiro"] != codigo_passageiro:  #Verifica se a reserva existe e pertence ao passageiro
        print("Reserva nao encontrada para este passageiro.")  
        return  # Encerra a funcao sem remover a reserva

    reservas.remove(reserva)  # Remove da lista a reserva encontrada
    print("Reserva anulada com sucesso.")  # Confirma a anulacao da reserva


#cria o menu com as operacoes dos passageiros
def menu_passageiros(): 
    opcao = -1  # Define um valor inicial para entrar no ciclo

    while opcao != 0:  # Repete o menu enquanto o utilizador nao escolher zero
        print("\nPASSAGEIROS")  
        print("1 - Cadastrar passageiro")
        print("2 - Consultar voos")  
        print("3 - Comparar voos")
        print("4 - Fazer reserva")
        print("5 - Alterar reserva") 
        print("6 - Anular reserva")
        print("0 - Voltar") 

        opcao = ler_opcao("Opcao: ")  #recebe a opcao escolhida

        if opcao == 1:  #verifica se foi escolhida a opcao um
            cadastrar_passageiro()  # Chama a funcao de cadastro de passageiro
        elif opcao == 2:  # Verifica se foi escolhida a opcao dois
            consultar_voos()  # Chama a funcao de consulta de voos
        elif opcao == 3:  # Verifica se foi escolhida a opcao tres
            comparar_voos()  # Chama a funcao de comparacao de voos
        elif opcao == 4:  # Verifica se foi escolhida a opcao quatro.
            fazer_reserva()  # Chama a funcao de reserva
        elif opcao == 5:  # Verifica se foi escolhida a opcao cinco
            alterar_reserva()  # Chama a funcao de alteracao de reserva
        elif opcao == 6:  # Verifica se foi escolhida a opcao seis
            anular_reserva()  # Chama a funcao de anulacao de reserva
        elif opcao != 0:  # Verifica se foi digitada uma opcao diferente das disponiveis
            print("Opcao invalida.")  # Informa que a opcao nao existe

        if opcao != 0:  # Verifica se o utilizador ainda nao escolheu voltar
            voltar()  # Aguarda ENTER antes de apresentar novamente o menu


# MENU PRINCIPAL


# define a funcao que apresenta os tres perfis do sistema.
def menu_principal():  # Inicia a funcao do menu principal.
    opcao = -1  # Define um valor inicial para entrar no ciclo.

    while opcao != 0:  # Mantem o menu principal ativo enquanto nao for escolhida a opcao zero
        print(" SISTEMA DE RESERVAS DE AVIAO")  
        print("1 - Gestao da aplicacao") 
        print("2 - Companhias de aviacao") 
        print("3 - Passageiros")  
        print("0 - Sair") 

        opcao = ler_opcao("Escolha o seu perfil: ")  # Recebe a opcao escolhida pelo utilizador.

        if opcao == 1:  # Verifica se o utilizador escolheu gestao
            menu_gestao()  # Abre o menu da gestao da aplicacao
        elif opcao == 2:  # Verifica se o utilizador escolheu companhias
            menu_companhias()  # Abre o menu das companhias de aviacao
        elif opcao == 3:  # Verifica se o utilizador escolheu passageiros
            menu_passageiros()  # Abre o menu dos passageiros.
        elif opcao == 0:  # Verifica se o utilizador escolheu sai
            guardar_dados()  # Guarda os dados antes de encerrar o programa
            print("Programa encerrado.")  # Informa que o programa terminou
        else:  # Executa este bloco quando a opcao nao corresponde a nenhuma das anteriores
            print("Opcao invalida.")  # Informa que a opcao digitada nao e valida

# Carrega os dados antes de iniciar e evita sobrescrever o arquivo se houver erro.
if carregar_dados():
    # CHAMADA DE FUNCAO: inicia a execucao do sistema pelo menu principal.
    menu_principal()  # Chama a funcao que apresenta os menus do programa.