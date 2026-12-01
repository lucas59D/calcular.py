def somar(a, b):
    resultado = a + b
    return resultado


n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))

total = somar(n1, n2)
print(f"A soma de {n1} e {n2} é {total}")
