# 09 - TRATAMENTO DE ERROS
# Erro em Python é "exceção": o programa PARA na hora.
# O try/except deixa você reagir em vez de quebrar.

# try:
#     idade = int(input("Idade: "))     # se digitarem "abc", dá erro aqui
# except ValueError:
#     print("Isso não é um número!")    # o programa continua vivo

# Erros que você mais vai ver:
# ValueError        -> tipo certo, valor errado    int("abc")
# TypeError         -> tipo errado                 "2" + 2
# KeyError          -> chave que não existe        pessoa["telefone"]
# IndexError        -> índice fora da lista        frutas[99]
# ZeroDivisionError -> divisão por zero            10 / 0

# Estrutura completa:
# try:      -> tenta
# except:   -> se der erro
# else:     -> se NÃO der erro
# finally:  -> sempre roda, dando erro ou não
