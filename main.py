import string
import secrets


def gerarSenha(senhaTitulo, quantidadeCaractere):
    print("""
    1. Somente números
    2. Somente letras
    3. Somente símbolos
    4. Números e letras
    5. números e símbolos
    6. Letras e símbolos
    7. Números, letras e símbolos
    """)

    opcaoSenha = input("Digite a opção desejada: ").strip()

    match opcaoSenha:
        case "1":
            cofreSenha[senhaTitulo] = "".join(
                secrets.choice(senhaNumero) for i in range(int(quantidadeCaractere))
            )
            return "Senha gerada com sucesso!"

        case "2":
            cofreSenha[senhaTitulo] = "".join(
                secrets.choice(senhaAlfabeto) for i in range(int(quantidadeCaractere))
            )
            return "Senha gerada com sucesso!"

        case "3":
            cofreSenha[senhaTitulo] = "".join(
                secrets.choice(senhaSimbolo) for i in range(int(quantidadeCaractere))
            )
            return "Senha gerada com sucesso!"

        case "4":
            cofreSenha[senhaTitulo] = "".join(
                secrets.choice(senhaNumero + senhaAlfabeto)
                for i in range(int(quantidadeCaractere))
            )
            return "Senha gerada com sucesso!"

        case "5":
            cofreSenha[senhaTitulo] = "".join(
                secrets.choice(senhaNumero + senhaSimbolo)
                for i in range(int(quantidadeCaractere))
            )
            return "Senha gerada com sucesso!"

        case "6":
            cofreSenha[senhaTitulo] = "".join(
                secrets.choice(senhaSimbolo + senhaAlfabeto)
                for i in range(int(quantidadeCaractere))
            )
            return "Senha gerada com sucesso!"

        case "7":
            cofreSenha[senhaTitulo] = "".join(
                secrets.choice(senhaNumero + senhaAlfabeto + senhaSimbolo)
                for i in range(int(quantidadeCaractere))
            )
            return "Senha gerada com sucesso!"

        case default:
            return "ERRO! Opcao incorreta."


def criarSenha():
    senhaTitulo = input("Digite o titulo da senha: ").strip()

    if senhaTitulo == "":
        return "ERRO. O titulo nao pode ser vazio."

    if senhaTitulo in cofreSenha:
        return "Erro. Essa senha existe."

    quantidadeCaractere = input("Digite a quantidade de caracteres da senha: ").strip()

    if quantidadeCaractere.isdigit() == False or int(quantidadeCaractere) == 0:
        return (
            "ERRO: a quantidade de caracteres precisa ser um numero inteiro positivo."
        )
    return gerarSenha(senhaTitulo, quantidadeCaractere)


def verSenha():
    if cofreSenha != {}:
        print("Senhas criadas: \n")
        print(cofreSenha)
        print("\n\n")
    else:
        print("\nNenhuma senha criada!\n")


def modificarSenha():
    senhaTitulo = input("Digite o titulo da senha que voce quer modificar: ").strip()

    if senhaTitulo == "":
        return "ERRO. O titulo nao pode ser vazio."

    if senhaTitulo not in cofreSenha:
        return "Erro. Essa senha não existe."

    quantidadeCaractere = input("Digite a quantidade de caracteres da senha: ").strip()

    if quantidadeCaractere.isdigit() == False or int(quantidadeCaractere) == 0:
        return (
            "ERRO: a quantidade de caracteres precisa ser um numero inteiro positivo."
        )

    return gerarSenha(senhaTitulo, quantidadeCaractere)


def deletarSenha():
    senhaTitulo = input("Digite o titulo da senha que voce quer deletar: ").strip()

    if senhaTitulo not in cofreSenha:
        return "Essa senha nao existe!"

    cofreSenha.pop(senhaTitulo)
    return "Senha excluida com sucesso!"


opcao = "0"
cofreSenha = dict()
senhaAlfabeto = string.ascii_letters
senhaNumero = string.digits
senhaSimbolo = string.punctuation


while opcao != "5":
    pass
    print("""1. Criar senha
2. Ver senhas criadas
3. Modificar senha
4. Deletar senha
5. Sair
    """)
    opcao = input("Escolha a opção: ").strip()

    match opcao:
        case "1":
            print(criarSenha())
            print("\n")
            continue

        case "2":
            verSenha()
            continue

        case "3":
            print(modificarSenha())
            print("\n")
            continue

        case "4":
            print(deletarSenha())
            print("\n")
            continue

        case "5":
            print("Saindo...")
            print("\n")
            continue

        case default:
            print("ERRO: Tente novamente!\n")
            print("\n")
            continue
