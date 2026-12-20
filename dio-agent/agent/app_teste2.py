import subprocess

def consultar_status():
    print("=== Consulta de Status do Sistema ===")

    comando = input("Digite o comando para consultar o status: ")

    try:
        resultado = subprocess.run(
            comando,
            shell=True,
            capture_output=True,
            text=True
        )

        print("\nResultado:")
        print(resultado.stdout)

        if resultado.stderr:
            print("Erro:", resultado.stderr)

    except Exception as erro:
        print("Falha na execução:", erro)


if __name__ == "__main__":
    consultar_status()
