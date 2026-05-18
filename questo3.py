usuario_correto = "admin"
senha_correta = "1234"

usuario = input("Digite o usuário: ")
senha = input("Digite a senha: ")

if usuario != usuario_correto:
    print("usuário não encontrado")
else:
    if senha == senha_correta:
        print("login bem sucedido")
    else:
        print("senha incorreta")