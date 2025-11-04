# --- Variáveis Globais ---
# Armazena nossa lista de contatos. Cada contato será um dicionário.
agenda = []
# Controla o ID único de cada contato
proximo_id = 1

# Autor Alexandre Alan

# --- Funções Auxiliares ---

def mostrar_menu():
    """Exibe o menu principal de opções para o usuário."""
    print("\n--- 📒 Agenda de Contatos ---")
    print("1. Cadastrar Contato")
    print("2. Listar Todos os Contatos")
    print("3. Pesquisar Contato por Nome")
    print("4. Atualizar Contato")
    print("5. Excluir Contato")
    print("6. Sair")
    print("-" * 30)
    return input("Escolha uma opção: ")

def buscar_contato_por_id(id_procurado):
    """Busca um contato na agenda pelo seu ID."""
    for contato in agenda:
        if contato["id"] == id_procurado:
            return contato
    return None

def formatar_contato(contato):
    """Retorna uma string formatada com os dados de um contato."""
    return f"ID: {contato['id']} | Nome: {contato['nome']} | Telefone: {contato['telefone']} | Email: {contato['email']}"

# --- Funções CRUD ---

def cadastrar_contato():
    """Adiciona um novo contato à agenda."""
    global proximo_id  # Informa que vamos usar a variável global
    
    print("\n--- 🆕 Novo Contato ---")
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    
    # Cria o dicionário do contato
    novo_contato = {
        "id": proximo_id,
        "nome": nome,
        "telefone": telefone,
        "email": email
    }
    
    # Adiciona na lista (memória)
    agenda.append(novo_contato)
    
    # Incrementa o ID para o próximo
    proximo_id += 1
    
    print(f"✅ Contato '{nome}' cadastrado com sucesso! (ID: {novo_contato['id']})")

def listar_contatos():
    """Exibe todos os contatos cadastrados na agenda."""
    print("\n--- 📋 Lista de Contatos ---")
    if not agenda:
        print("A agenda está vazia.")
        return
        
    for contato in agenda:
        print(formatar_contato(contato))

def pesquisar_contato():
    """Pesquisa contatos por uma parte do nome."""
    print("\n--- 🔎 Pesquisar Contato ---")
    nome_procurado = input("Digite o nome (ou parte) para pesquisar: ").lower()
    
    resultados = []
    for contato in agenda:
        if nome_procurado in contato["nome"].lower():
            resultados.append(contato)
            
    if not resultados:
        print(f"Nenhum contato encontrado com o termo '{nome_procurado}'.")
        return
        
    print(f"Resultados encontrados ({len(resultados)}):")
    for contato in resultados:
        print(formatar_contato(contato))

def atualizar_contato():
    """Atualiza os dados de um contato existente."""
    print("\n--- 🔄 Atualizar Contato ---")
    
    try:
        id_para_atualizar = int(input("Digite o ID do contato que deseja atualizar: "))
    except ValueError:
        print("❌ Erro: ID inválido. Deve ser um número.")
        return

    contato = buscar_contato_por_id(id_para_atualizar)
    
    if contato is None:
        print(f"❌ Erro: Contato com ID {id_para_atualizar} não encontrado.")
        return
        
    print("Deixe em branco para manter a informação atual.")
    
    # Pede os novos dados
    nome = input(f"Nome ({contato['nome']}): ")
    telefone = input(f"Telefone ({contato['telefone']}): ")
    email = input(f"Email ({contato['email']}): ")
    
    # Atualiza apenas os campos que foram preenchidos
    if nome:
        contato["nome"] = nome
    if telefone:
        contato["telefone"] = telefone
    if email:
        contato["email"] = email
        
    print(f"✅ Contato ID {contato['id']} atualizado com sucesso!")

def excluir_contato():
    """Remove um contato da agenda."""
    print("\n--- ❌ Excluir Contato ---")
    
    try:
        id_para_excluir = int(input("Digite o ID do contato que deseja excluir: "))
    except ValueError:
        print("❌ Erro: ID inválido. Deve ser um número.")
        return

    contato = buscar_contato_por_id(id_para_excluir)
    
    if contato is None:
        print(f"❌ Erro: Contato com ID {id_para_excluir} não encontrado.")
        return
        
    print("Contato encontrado:")
    print(formatar_contato(contato))
    
    confirmacao = input("Tem certeza que deseja excluir este contato? (s/n): ").lower()
    
    if confirmacao == 's' or confirmacao == 'sim':
        agenda.remove(contato)
        print("✅ Contato excluído com sucesso.")
    else:
        print("Operação cancelada.")

# --- Loop Principal ---

def main():
    """Função principal que executa o loop do programa."""
    while True:
        opcao = mostrar_menu()
        
        if opcao == '1':
            cadastrar_contato()
        elif opcao == '2':
            listar_contatos()
        elif opcao == '3':
            pesquisar_contato()
        elif opcao == '4':
            atualizar_contato()
        elif opcao == '5':
            excluir_contato()
        elif opcao == '6':
            print("Saindo da agenda... Até logo!")
            break  # Encerra o loop while
        else:
            print("❌ Opção inválida! Por favor, tente novamente.")
            
        # Pausa para o usuário ler a saída
        input("\nPressione Enter para continuar...")

# Executa o programa
if __name__ == "__main__":
    main()