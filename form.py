
academico1 = {"nome": "Ana", "idade": 20, "curso": "Sistemas da Informação"}
academico2 = {"nome": "Maria", "idade": 22, "curso": "Engenharia de Software"}

print(academico1)
print("Nome de academico1: " + academico1["nome"])

print(academico2)
print("Curso de academico2: " + academico2["curso"])


print("\nDicionário original:", academico1)


print("get():", academico1.get("nome"))
print("keys():", academico1.keys())
print("values():", academico1.values())
print("items():", academico1.items())


academico1.update({"idade": 21, "semestre": 3})
print("update():", academico1)


academico1.setdefault("turno", "Noturno")
print("setdefault():", academico1)


academico1.pop("semestre")
print("pop():", academico1)


academico1.popitem()
print("popitem():", academico1)


novo_academico = academico1.copy()
print("copy():", novo_academico)


novo_dicionario = dict.fromkeys(["nome", "idade", "curso"], "Não informado")
print("fromkeys():", novo_dicionario)

print("\nNome de academico1:", academico1["nome"])
print("Curso de academico2:", academico2["curso"])
