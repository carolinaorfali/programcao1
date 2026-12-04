# Exemplo de plicação com navegação de menus
# Ideal para aplicações de linha de comandos
#
# Este exemplo demonstra como criar menus interativos e selecionar opções de forma genérica.
# O exemplo está construído de forma a possibilitar a leitura de menus a partir de diferentes fontes, 
# como base de dados ou ficheiros.
# A abordagem funcional permite definir a origem de dados de forma flexível, facilitando a reutilização de funções

from modules.is_string_literal import is_num_literal as inl
import modules.func_listas as fl
import modules.func_dicio as fd
"""importação de módulos em pasta diferente da aplicação"""

def make_menu () -> dict:
    """Função para iniciar o menu: Função genérica de povoamento de dicionários.
       A utilização de uma função garante a reusabilidade do código
       facilitando a leitura em base de dados ou ficheiro"""    
    menu = {}
    menu[1]='opção 1'    
    menu[2]='opção 2'
    menu[3]='opção 3'
    return menu

def build_airp () -> dict:
    """Função para povoar lista de aeroportos
        Utiliza a função anterior para uma situação concreta
    """    
    menu = {}
    aeroporto = ['LISBOA - Aeroporto Humberto Delgado' ,'Lisboa','Portugal']
    menu['LIS']=aeroporto   
    menu['OPO']=['PORTO - Aeroporto Francisco Sá Carneiro','Porto','Portugal']
    menu['FAO']='FARO - Aeroporto de Faro'
    return menu

def show_menu (menu: dict) -> int:
    """Função para apresentar o menu em ecrã e obter a opção seleccionada pelo utilizador.
       Caso genérico para seleccionar opções disponíveis num dicionário
    Args:
        menu (dict): Dicionário contendo as opções do menu.
    Returns:
        int: Opção seleccionada pelo utilizador.
    """
    opcaoMenu = 0
    for ordem,desc in menu.items():
        print(f'{ordem}: {desc}')
    while opcaoMenu not in menu.keys():
        print('escolha uma opção do menu:')
        opcaoMenu = input('-->')
        if inl(opcaoMenu):
            opcaoMenu = int(opcaoMenu)
    return int(opcaoMenu)

def get_airp (menu: dict) -> str:
    """Função para seleccionar aeroporto"""
    opcaoMenu = ''
    for ordem,desc in menu.items():
        print(f'{ordem}: {desc}')
    while opcaoMenu not in menu.keys():
        print('escolha um aeroporto:')
        opcaoMenu = input('-->')
    return opcaoMenu

if __name__ == "__main__":
    """Esta condição garante que a aplicação só vai iniciar neste ponto"""
    myMenu = make_menu()
    opcao = show_menu(myMenu)
    print(f'{opcao} --> {myMenu[opcao]}')
    fd.lista_dicio(myMenu)

    myAirports = build_airp()
    opcao = get_airp(myAirports)
    if myAirports[opcao].__class__ is list: # se for com dicionario, substrituir list por dict
        fl.lista_lista(myAirports[opcao])
    else:
        print(f'{opcao} --> {myAirports[opcao]}')

    # aeroporto = 'LAX'
    # print(f'{aeroporto},{myAirports.get(aeroporto, "Aeroporto não encontrado")}')        