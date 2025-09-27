# ============================
# Sistema de Gerenciamento de Biblioteca
# ============================

# Estruturas de dados
biblioteca = []
emprestimos = {}  # chave = nome do usuário, valor = lista de títulos emprestados


# ----------------------------
# Funções principais
# ----------------------------
def adicionar_livro():
    titulo = input("Título do livro: ")
    autor = input("Autor do livro: ")
    copias = int(input("Número de cópias disponíveis: "))

    livro = {"titulo": titulo, "autor": autor, "copias": copias}
    biblioteca.append(livro)
    print(f"✅ Livro '{titulo}' adicionado com sucesso!")


def listar_livros():
    if not biblioteca:
        print("⚠️ Nenhum livro cadastrado na biblioteca.")
        return
    print("\n=== LIVROS DISPONÍVEIS ===")
    for idx, livro in enumerate(biblioteca, start=1):
        print(f"{idx}. {livro['titulo']} — {livro['autor']} | Cópias: {livro['copias']}")


def emprestar_livro():
    usuario = input("Nome do usuário: ")
    titulo = input("Título do livro a emprestar: ")

    for livro in biblioteca:
        if livro["titulo"].lower() == titulo.lower():
            if livro["copias"] > 0:
                livro["copias"] -= 1
                emprestimos.setdefault(usuario, []).append(livro["titulo"])
                print(f"📖 Empréstimo realizado! '{livro['titulo']}' emprestado para {usuario}.")
            else:
                print("❌ Não há cópias disponíveis para este livro.")
            return
    print("⚠️ Livro não encontrado.")


def devolver_livro():
    usuario = input("Nome do usuário: ")
    titulo = input("Título do livro a devolver: ")

    if usuario in emprestimos and titulo in emprestimos[usuario]:
        emprestimos[usuario].remove(titulo)
        for livro in biblioteca:
            if livro["titulo"].lower() == titulo.lower():
                livro["copias"] += 1
                print(f"📚 Devolução realizada! '{titulo}' devolvido por {usuario}.")
                return
    print("⚠️ Devolução inválida: livro não encontrado nos empréstimos do usuário.")


def verificar_disponibilidade():
    titulo = input("Título do livro a verificar: ")
    for livro in biblioteca:
        if livro["titulo"].lower() == titulo.lower():
            if livro["copias"] > 0:
                print(f"✅ '{livro['titulo']}' está disponível ({livro['copias']} cópias).")
            else:
                print(f"❌ '{livro['titulo']}' não possui cópias disponíveis.")
            return
    print("⚠️ Livro não encontrado na biblioteca.")


def mostrar_emprestimos_usuario():
    usuario = input("Nome do usuário: ")
    if usuario in emprestimos and emprestimos[usuario]:
        print(f"\n📖 Livros emprestados para {usuario}:")
        for idx, titulo in enumerate(emprestimos[usuario], start=1):
            print(f"{idx}. {titulo}")
    else:
        print(f"⚠️ {usuario} não possui livros emprestados.")


# ----------------------------
# Menu principal
# ----------------------------
def menu():
    while True:
        print("\n=== MENU BIBLIOTECA ===")
        print("1 - Adicionar livro")
        print("2 - Listar livros")
        print("3 - Emprestar livro")
        print("4 - Devolver livro")
        print("5 - Verificar disponibilidade de um livro")
        print("6 - Mostrar livros emprestados de um usuário")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_livro()
        elif opcao == "2":
            listar_livros()
        elif opcao == "3":
            emprestar_livro()
        elif opcao == "4":
            devolver_livro()
        elif opcao == "5":
            verificar_disponibilidade()
        elif opcao == "6":
            mostrar_emprestimos_usuario()
        elif opcao == "0":
            print("👋 Encerrando o sistema da biblioteca...")
            break
        else:
            print("❌ Opção inválida! Tente novamente.")


# Executar programa
if __name__ == "__main__":
    menu()
