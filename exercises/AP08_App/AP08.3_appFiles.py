# Exemplo para demonstração do uso de ficheiros para persistência de dados em aplicações Python
from pathlib import Path
"""Módulo para demonstração de persistencia de dados aplicacionais utilizando ficheiros"""

# Questão essencial: onde ficam os ficheiros de dados da aplicação?
# Resposta simples: sem outra indicação prévia, os ficheiros ficam no diretório de trabalho atual da aplicação,
#                   que é a root do 'venv' ou de a pasta base do projecto/workspace
# No entanto, pode-se especificar um caminho absoluto ou relativo para os ficheiros de dados.
#
# como encontrar a pasta actual de trabalho:
#   Path.cwd() retorna o diretório de trabalho atual como um objeto Path.
#   Exemplo:
#       print(Path.cwd())
#
# Pode-se alterar o diretório a utiliziar?
#   Sim, utilizando Path.chdir(novo_diretorio)
#   Exemplo:
#       Path.chdir('./novo/diretorio')
#       O novo caminho pode ser relativo - começa por './' ou '../' - ou absoluto - começa por '/'
# e se o directório já existir?
#   Path.chdir() apenas altera o diretório de trabalho atual, não cria diretórios.
# E se NÃO existir o diretório?
#   Para criar um diretório se não existir, pode-se usar Path.mkdir(parents=True, exist_ok=True)
#   onde 
#       'parents=True' cria toda a estrutura de diretórios indicada no caminho 
#       'exist_ok=True' evita erro se o diretório já existir.
#   Exemplo:
#       Path('./novo/diretorio').mkdir(parents=True, exist_ok=True)
#       Path.chdir('./novo/diretorio')
#
# E se se pretender que o directorio seja criado na pasta da aplicação e não na root do projecto?
#   Nesse caso, podemos atribuir à path o directório do ficheiro actual:
#       path = Path(__file__).parent / 'dados'
#   NOTA: pode não ser uma boa-prática utilizar o ficheiro actual como referência para o diretório de dados
#         Uma aplicação tem vários ficheiros e o diretório de dados pode não estar sempre na mesma localização relativa
#         É sempre melhor definir um caminho de dados fixo ou configurável para a aplicação

def make_menu () -> dict:
    """Função para iniciar o menu
       A utilização de uma função garante a reusabilidade do código
       facilitando a leitura em base de dados ou ficheiro"""    
    menu = {}
    menu[1]='opção 1'    
    menu[2]='opção 2'
    menu[3]='opção 3'
    return menu

def build_airp () -> dict:
    """Função para povoar lista de aeroportos"""    
    menu = {}
    aeroporto = ['LISBOA - Aeroporto Humberto Delgado' ,'Lisboa','Portugal']
    menu['LIS']=aeroporto   
    menu['OPO']='PORTO - Aeroporto Francisco Sá Carneiro'
    menu['FAO']='FARO - Aeroporto de Faro'
    return menu

def lista_dicio (dct: dict) -> None:       
    """Função para apresentar um dicionário em ecrã"""
    for item in dct.keys():
            print(f'{item}: {dct[item]}')  

def listar_arquivos(diretorio: str) -> list:
    """Função que lista todos os arquivos em um diretório."""
    p = Path(diretorio)
    arquivos = [str(arquivo) for arquivo in p.iterdir() if arquivo.is_file()]
    return arquivos 

def ler_arquivo(caminho_arquivo: str) -> str:
    """Função que lê o conteúdo de um arquivo e retorna como string."""
    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
        conteudo = arquivo.read()
    return conteudo 

def escrever_arquivo(caminho_arquivo: str, conteudo: str) -> None:
    """Função que escreve conteúdo a um ficheiro. O ficheiro é criado se não existir."""
    with open(caminho_arquivo, 'w', encoding='utf-8') as arquivo:
        arquivo.write(conteudo)

def acrescenta_arquivo(caminho_arquivo: str, conteudo: str) -> None:
    """Função que adiciona conteúdo a um ficheiro. O ficheiro é criado se não existir."""
    with open(caminho_arquivo, 'a', encoding='utf-8') as arquivo:
        arquivo.write(conteudo)

def string_to_dicio(texto: str) -> dict:
    """Função que converte uma string formatada em dicionário."""
    dicio = {}
    linhas = texto.splitlines()
    for linha in linhas:
        chave, valor = linha.split(' - ', 1)
        dicio[int(chave)] = valor
    return dicio


# Caminho absoluto
# path = 'C:/WorkingArea/Developer/Python/ficheiros'
# localização do ficheiro actual
# path = Path(__file__).parent / 'dados'
# Root do projecto/worspace
path = './dados'


if __name__ == "__main__":

    myMenu = make_menu()
    myAirports = build_airp()
    if not Path(path).is_dir():
        Path(path).mkdir(parents=True, exist_ok=True)
        print(f'Diretório {path} criado.')
    else:
        print(f'Diretório {path} já existe.')
    """
    menus_w = ''
    for opcao, desc in myMenu.items():
        menus_w += f'{opcao} - {desc}\n'
    escrever_arquivo(f'{path}/menu.txt', menus_w)

    menus_r = ler_arquivo(f'{path}/menu.txt')
    print(menus_r)    

    newMenu = {}
    itens_r = menus_r.splitlines()
    for item in itens_r:
        newMenu[int(item.split(' - ')[0])] = item.split(' - ')[1]
    lista_dicio(newMenu)

    newMenu[4] = 'opção 4 adicionada'    
    acrescenta_arquivo(f'{path}/menu.txt', f'4 - {newMenu[4]}\n')

    lista_dicio(newMenu)
    """
    # Verificar se o ficheiro de menus existe e se tem conteúdo
    menu_file = f'{path}/menu.txt'
    print("Verificando o ficheiro de menus...")
    if Path(menu_file).is_file() and Path(menu_file).stat().st_size > 0:
        print("Ficheiro de menus existe e tem conteúdo. A ler o ficheiro...")
        mymenu = string_to_dicio(ler_arquivo(menu_file))
    else:
        print("Ficheiro de menus não existe ou está vazio. A criar o menu de raiz...")
        mymenu = make_menu()

    print("Conteúdo do ficheiro de menus:")
    lista_dicio(mymenu)

    menus_w = ''
    for opcao, desc in mymenu.items():
        menus_w += f'{opcao} - {desc}\n'
    escrever_arquivo(f'{path}/menu.txt', menus_w)