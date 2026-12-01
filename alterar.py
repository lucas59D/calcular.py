aluno = {
    "nome": "Maria",
    "idade": 20,
    "curso": "Ciência da Computação"
}

print(aluno)
print("Nome:", aluno["nome"])
print("Curso:", aluno.get("curso"))

# Alterando e adicionando valores
aluno["idade"] = 21
aluno["cidade"] = "Joinville"

# Removendo uma chave
del aluno["curso"]

print(aluno)
