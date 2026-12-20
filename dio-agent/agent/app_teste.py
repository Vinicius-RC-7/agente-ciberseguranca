import json

ARQUIVO_USUARIOS = "usuarios.json"


def cadastrar_usuario(username, password):
    try:
        with open(ARQUIVO_USUARIOS, "r") as arquivo:
            usuarios = json.load(arquivo)
    except FileNotFoundError:
        usuarios = {}

    usuarios[username] = {
        "password": password
    }

    with open(ARQUIVO_USUARIOS, "w") as arquivo:
        json.dump(usuarios, arquivo, indent=4)

    print("Usuário cadastrado com sucesso!")


def autenticar_usuario(username, password):
    try:
        with open(ARQUIVO_USUARIOS, "r") as arquivo:
            usuarios = json.load(arquivo)
    except FileNotFoundError:
        print("Nenhum usuário cadastrado.")
        return False

    if username not in usuarios:
        return False

    if usuarios[username]["password"] == password:
        return True

    return False


if __name__ == "__main__":
    usuario = input("Digite seu usuário: ")
    senha = input("Digite sua senha: ")

    cadastrar_usuario(usuario, senha)

    if autenticar_usuario(usuario, senha):
        print("Login autorizado!")
    else:
        print("Credenciais inválidas!")
