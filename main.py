# revisao
# contexto
# criar variavel
# ja inserido no sistema

nome = 'python' # string
#perguntando ao usuario
cidade = input('informe o nome da sua cidade') # string

idade = 31 # int
ano = int(input('informe o ano que voce nasceu')) # int

altura = 1.73 # float - decimal
altura = float(input('qual sua altura')) # float

# listas ( armazenar diversos dados em uma váriavel)
# dicionários (guarda chaves e valores)
# combinação de lista com dicionario (crio uma ideia de tabela)

# lista
frutas = ["banana","Maça","laranja"]
print(frutas[1])
nova_fruta = input('informe o nome da nova fruta')
# que para adicionar um novo valor em uma lista eu uso o método append
frutas.append(nova_fruta)
# quero apagar um registro da lista
frutas.pop(-1)

# dicionario
pessoa = {
    "nome": "maria",
    "idade": 31,
    "cidade": "iguape"
}

print(pessoa["nome"])

# ----- caso 1 (criando uma dataset com listas e dicionarios) ----

alunos = {
    "nome": ["Samuel","Robson","Carrie","Eric","Rafael","Batista","Sabrina", "Henrique"],
    "idade":[20,21,22,23,24,25,26,27]
}

print(alunos["nome"][3])

# parte 2- conceitos

