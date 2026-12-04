# Nos scripts de python visto até ao momento, o código é executado sequencialmente, ou seja, linha a linha, de cima para baixo.
# A introdução de funções permite organizar o código em blocos reutilizáveis, melhorando a legibilidade e manutenção.
# As funções não são executadas pela ordem em que aparecem no código, apenas quando são chamadas, permitindo maior controlo sobre o fluxo do programa.
# Mesmo assim, a execução do código é sequencial fora das funções, ou seja, as instruções fora das funções continuam a ser executadas pela ordem em que aparecem.
# Após a última instrução fora das funções ser executada, o programa termina. Se só existirem funções definidas, nada será executado.
#
# Um controlo maior e mais útil da execução de código pode implementado introduzindo um ponto de entrada explícito, que define onde a execução do programa deve começar.
# Este ponto é definido através da utilização da condição if __name__ == "__main__":, 
# Desta forma, a execução deixa de ser sequencial e passa a ser controlada pelo ponto de entrada definido.
# Outra vantagem é que o código dentro deste bloco só será executado quando o script for executado diretamente, mas não quando for importado como módulo em outro script. 
# Isto permite que o script funcione tanto como aplicação independente quanto como biblioteca de funções para outros scripts.
#

# Vejamos um exemplo conhecido de utilização do ponto de entrada explícito: Guess the Number
# Mais do que demonstração do uso do ponto de entrada explícito, este exemplo mostra como organizar uma aplicação simples,
# tirando partido das opções de desenho e arquitectura disponibilizados por esta abordagem.
from math import ceil, log2
import random
# da lição 6: importação de funções de utilizador
from modules.is_string_literal import is_num_literal as inl

# Conceito: VARIÁVEIS GLOBAIS
# As variáveis globais são definidas fora de qualquer função e podem ser acedidas e modificadas por qualquer função no mesmo módulo.
# A maior vantagem das variáveis globais é que permitem partilhar estado entre diferentes funções sem necessidade de passar parâmetros explicitamente.
# No entanto, o uso excessivo de variáveis globais pode tornar o código mais difícil de entender e manter, 
# pois dificulta a identificação de todos os pontos onde a varável é tratadas e cria dependências não evidentes entre funções.
# Todas as variáveis globais devem ser definidas no início do módulo, antes de qualquer função que as utilize, 
# e têm que ter um atribução de valor, mesmo que 'None'.
#
# Boas práticas para variáveis globais:
# - Definir todas as variáveis globais no início do módulo.
# - Atribuir um valor inicial a todas as variáveis globais, mesmo que seja 'None'.
# - Utilizar a palavra-chave 'global' dentro das funções que vão modificar essas variáveis.
# - Limitar o uso de variáveis globais apenas ao estritamenten ecessário. Dar preferência a passar parâmetros e retornar valores das funções.
lmin = 1
lmax = None
maxtries = None
numbertoguess = None
guess = ""
atempts = 1   
tries = {}   

# Boas práticas:
# Definir funções para encapsular a lógica de programação
# Deve utilizar-se funções para evitar repetição de código e isolar rotinas mais complexas
# Estas medidas ajudam a tornar o código mais modular, legível e fácil de manter.
def lista_dic(dicionario):
    """Imprime o dicionário de tentativas e o total de tentativas realizadas.
    Args:
        dicionario (dict): Dicionário contendo as tentativas realizadas.
    """
    print(dicionario)
    for chave,valor in dicionario.items():
        print(f'total de tentativas: {len(dicionario)}')
        print(f'{chave}ª tentativa --> Valor: {valor}')

def get_number():
    """Obtém o número máximo e gera o número a adivinhar.
    Modifica as variáveis globais lmax e numbertoguess.
    """
# dentro de uma função, as variáveis globais que vão ser alteradas têm que ser declaradas 
# com a palavra-chave 'global', de modo a distingui-las das variáveis locais (que podem ter o mesmo nome).
    global lmax, numbertoguess
    lmax = int(input("Insere o valor máximo: "))
    while not inl(lmax):
        print(f'Valor invalido, tem que serinteiro positivo')
        lmax = (input("Insere o valor máximo"))
    lmax = int(lmax)
    numbertoguess = random.randint(lmin,lmax)
#   Opção 2: Retornar o número gerado em vez de usar a variável global
#   return random.randint(lmin,lmax)

def get_maxtries():
    """Calcula o número máximo de tentativas com base no valor máximo.
    Modifica a variável global maxtries.
    """
    global maxtries
    maxtries = ceil(log2(lmax))+1

# Ponto de entrada do programa
if __name__ == "__main__":
    get_number()
    get_maxtries()
    print(f"Número máximo de tentativas: {maxtries}")
#   Opção 2: usar o numero produzido pela função em vez de variável global
#   numbertoguess = get_number()
    while guess != numbertoguess and guess != 'end' and atempts <= maxtries:

        print(f'escreve um numero de {lmin} a {lmax} ou "end" para sair:') 
        guess = input(f'{atempts}ª tentativa -->')  
      #  print(f"guess: {guess}; numbertoguess: {numbertoguess}; atempts: {atempts}")
        if guess == 'end':
            print(f"O número era {numbertoguess}")
            lista_dic(tries)
        elif atempts > maxtries:
            print("Número máximo de tentativas atingido.")
            print(f"O número era {numbertoguess}")
            lista_dic(tries)
        else:  
            if inl(guess):
                guess = int(guess)
                if guess < lmin or guess > lmax:
                    print(f'numero inválido, tem que estar entre {lmin} e {lmax}')
                else: 
                    tries[atempts] = guess  
                    if guess == numbertoguess:
                        print(f'Acertaste!!! utilizaste {atempts} para acertar o número {numbertoguess}')
                        lista_dic(tries)
                    elif guess > numbertoguess:
                        print("menos...")
                    else:
                        print("mais...")
            else:
                print(f"{guess} não é um número")
                print("tenta novamente!")

        atempts += 1
    # END WHILE    
    print("Até à próxima...")
