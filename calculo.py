senha_correta = "python123"

while True:
    senha = input("Digite a senha (ou 'sair' para encerrar): ")

    if senha == "sair":
        print("Programa encerrado pelo usuário.")
        break

    if senha == senha_correta:
        print("Acesso liberado!")
        break

    print("Senha incorreta, tente novamente.")

print("Fim do programa.")
