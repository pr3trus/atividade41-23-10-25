# Validação de Login com While
# Permita que o usuário tente fazer login até digitar a senha correta ("1234"). Mostre uma mensagem de erro a cada tentativa incorreta.
senha = "1234"
senha1 = input("Digite sua senha: ")
while senha1 != senha:
    print("senha incorreta")
    senha1 = input("Digite sua senha: ")
if senha1 == senha:
    print("Senha correta")