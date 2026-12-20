import os

DIRETORIO_BASE = "arquivos"


def visualizar_arquivo(nome_arquivo):
    caminho = os.path.join(DIRETORIO_BASE, nome_arquivo)

    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read()

        return conteudo

    except FileNotFoundError:
        return "Arquivo não encontrado."

    except PermissionError:
        return "Permissão negada."


if __name__ == "__main__":
    nome = input("Digite o nome do arquivo: ")

    resultado = visualizar_arquivo(nome)

    print("\nConteúdo:")
    print(resultado)
