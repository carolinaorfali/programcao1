import math

def is_num_literal(s: str) -> bool:
    """Verifica se a string s representa um número inteiro positivo."""
    if s.startswith('-'):
        return False
    return is_int_literal(s)

def is_int_literal(s: str) -> bool:
    """Verifica se a string s representa um inteiro.
    A função isnumeric() não reconhece o sinal '-' como parte de um número."""
    s = s.strip()
    return s.isdigit() or (
        s[:1] in {"+", "-"} and s[1:].isdigit()
    )

def is_literal(s: str, *, allow_inf_nan: bool = False) -> bool:
    try:
        x = float(s.strip())
        return True
    except Exception as ex:
        return False


def is_float_literal(s: str, *, allow_inf_nan: bool = False) -> bool:
    try:
        x = float(s.strip())
    except (ValueError, TypeError):
        print(f'"{s}" não é um literal float válido.')       
        return False
#       trata erros conhecidos, no caso de conversão falhada de string para float
#       Podem ser utilizadas tantas instruções except quantas forem necessárias para particularizar o tratamento de erros
#    if not allow_inf_nan and (math.isinf(x) or math.isnan(x)):
#        return False   # INF(inity) e NaN (Not a Number) são constantes especiais reconhecidas como numericas/float
                        # representam, respectivamente, o infinito e um valor indeterminado 
                        # Descomentar as duas linhas para não aceitar INF e NaN como valores numéricos
    except Exception as ex:
        print(f"erro não identificado: {type(ex).__name__}: {ex}")
#       trata erros não previstos (unhandled exceptions)        
#       Exception é a classe base para os erros em Python, captura todos os tipos de erros
#       A instrução 'except Exception as ex' deve ser colocada após todas as outras instruções 'except', 
#       de modo  a não impedir a captura dos erros específicos
        return False
    else:
        return True

# o 'except' identifica erros que podem ocorrer durante a execução do código e inicia um bloco de código e executar em caso de erro
# pode ser escrito como:
#   except Exception:
# ou
#   except:
# ou
#   except «TipoDeErro»:
#   «TipoDeErro» pode ser obtido consultando a documentação do Python ou executando código que gera erros
# ou, para capturar vários tipos de erros:
#   except («TipoDeErro1», «TipoDeErro2»):
#   No exemplo acima:
#       ValueError: erro gerado quando a conversão de string para float falha
#       TypeError: erro gerado quando a função recebe um argumento de tipo errado

# Exemplos de uso da função is_float_literal()
# print('escreve um valor para verificar se é numero')
# teste = input('-->')
# print(f'{teste}:{float(teste)}')
# print(f'{teste} :: {is_float_literal(teste)}')

# if is_literal(teste):
#    print(f'{float(teste)*2}')
# else:
#    print('não é número válido')

