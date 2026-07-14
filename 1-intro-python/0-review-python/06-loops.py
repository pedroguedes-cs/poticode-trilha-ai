# 06 - LOOPS
# Repetir. Precisa das coleções do arquivo 05: o for percorre elas.


# FOR - quando você sabe no que vai passar (uma lista, um texto, um range).
# for fruta in frutas:
#     print(fruta)

# for i in range(5):        # 0, 1, 2, 3, 4  (o 5 NÃO entra)
#     print(i)

# Percorrendo um dicionário:
# for chave, valor in pessoa.items():
#     print(chave, "=", valor)


# WHILE - quando você não sabe quantas vezes; repete ENQUANTO for verdade.
# while resposta != "sair":
#     resposta = input("Digite: ")

# CUIDADO: se a condição nunca virar falsa, o programa trava (loop infinito).

# break     -> sai do loop agora
# continue  -> pula para a próxima volta


# LIST COMPREHENSION - o for compacto, escrito dentro de uma lista.
# Você vai ver isso em todo código de IA.
# dobros = [n * 2 for n in numeros]
# pares  = [n for n in numeros if n % 2 == 0]
