# 05 - COLEÇÕES: LISTAS, TUPLAS E DICIONÁRIOS
# Três formas de guardar vários valores numa variável só.
# A diferença entre elas é a pergunta: dá pra mudar? como eu acesso?


# LISTA []  - ordenada e MUTÁVEL. Use quando a quantidade varia.
# frutas = ["maçã", "uva", "pera"]
# frutas[0]              # "maçã"  (a contagem começa em ZERO)
# frutas[-1]             # "pera"  (índice negativo conta de trás pra frente)
# frutas.append("kiwi")  # adiciona no fim
# frutas.remove("uva")   # tira pelo valor
# len(frutas)            # quantos itens


# TUPLA ()  - ordenada e IMUTÁVEL. Depois de criada, não muda.
# Use pra dados que andam juntos e não devem mudar.
# ponto = (10, 20)
# ponto[0]               # 10
# ponto[0] = 99          # ERRO! tupla não aceita alteração
# x, y = ponto           # desempacota: x = 10, y = 20


# DICIONÁRIO {}  - pares CHAVE: VALOR. Acessa pelo nome, não pela posição.
# É o formato de resposta de API e de arquivo JSON. Vai usar muito.
# pessoa = {"nome": "Maria", "idade": 25}
# pessoa["nome"]              # "Maria"
# pessoa["email"] = "m@x.com" # adiciona uma chave nova
# pessoa.get("telefone")      # None se não existir (não quebra o programa)
# pessoa.keys()               # as chaves
# pessoa.values()             # os valores
