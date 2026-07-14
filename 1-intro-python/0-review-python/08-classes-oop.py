# 08 - CLASSES (ORIENTAÇÃO A OBJETOS)
# Uma classe é um molde. O objeto é o que sai do molde.
# Junta DADOS (atributos) + AÇÕES (métodos) na mesma caixa.

# class Pessoa:
#
#     def __init__(self, nome, idade):   # construtor: roda ao criar o objeto
#         self.nome = nome               # atributo (o dado que o objeto guarda)
#         self.idade = idade
#
#     def saudar(self):                  # método = função dentro da classe
#         return f"Olá, eu sou {self.nome}"

# Criando objetos a partir do molde (instâncias):
# maria = Pessoa("Maria", 25)
# joao  = Pessoa("João", 30)

# maria.nome        # "Maria"     -> acessa o atributo
# maria.saudar()    # "Olá, eu sou Maria"  -> chama o método

# self = "este objeto aqui". É sempre o 1º parâmetro do método,
# mas você NÃO passa ele na hora de chamar. O Python passa sozinho.
