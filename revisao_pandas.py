import pandas as pd
# estou importando a biblioteca pandas no meu sistema e apelido ela de pd
# se é a primeira vez que eu uso, devo usar no terminal o comando pip install pandas

funcionarios = pd.DataFrame({
    "id_funcionario":[1,2,3,4],
    "nome_funcionario": ["Aline","André","Paulo","Luiz"],
    "departamento_id":[100,200,300,400]
})

departamento = pd.DataFrame({
    "departamento_id": [100,200,300,400],
    "nome_departamento": ["TI","RH","Manutenção","Financeiro"]
})

# unir dados
# o comando merge() vai unir tabelas
# ele precisa de 3 atributos - tabela principal - tabela com outros dados - campo referencia 
funcionariosDepartamento = pd.merge(funcionarios, departamento, on="departamento_id")
print(funcionariosDepartamento)
# o comando on = "join"

# irei filtrar
# chama a tabela unida[indexa com ela mesma e o campo que eu quero] == 'condição'
print(funcionariosDepartamento[funcionariosDepartamento['nome_departamento'] == "TI"])


