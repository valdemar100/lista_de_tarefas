import sqlite3

# Conecta ao banco (ou cria se não existir)
con = sqlite3.connect("tarefas.db")
cur = con.cursor()

# Cria tabela
cur.execute("""
CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    tarefa TEXT NOT NULL
)
""")
con.commit()

def adicionar_tarefa(nome_pessoa, tarefa):
    cur.execute("INSERT INTO tarefas (nome, tarefa) VALUES (?, ?)", (nome_pessoa, tarefa))
    con.commit()
    print("Tarefa adicionada com sucesso!")

def listar_tarefas():
    cur.execute("SELECT id, nome, tarefa FROM tarefas")
    tarefas = cur.fetchall()
    if not tarefas:
        print("Nenhuma tarefa cadastrada ainda.")
    for row in tarefas:
        print(f"ID: {row[0]} | Nome: {row[1]} | Tarefa: {row[2]}")

def menu():
    while True:
        print("\nMenu:")
        print("1 - Adicionar tarefa")
        print("2 - Ver lista de tarefas")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if not opcao.isdigit():
            print("Digite apenas números!")
            continue
    
        opcao = int(opcao)

        if opcao == 1:
            nome_pessoa = input("Digite seu nome: ").strip()
            tarefa = input("Digite a tarefa que deseja adicionar: ").strip()

            if not nome_pessoa or not tarefa:
                print("Erro: você precisa preencher os campos!")
                continue

            adicionar_tarefa(nome_pessoa, tarefa)

            continuar = input("Deseja adicionar outra tarefa? (s/n): ").lower()
            if continuar == "n":
                print("\nLista de tarefas cadastradas:")
                listar_tarefas()
                break

        elif opcao == 2:
            print("\nLista de tarefas cadastradas:")
            listar_tarefas()

        elif opcao == 3:
            print("Encerrando programa...")
            con.close()
            break

        else:
            print("Opção inválida, tente novamente!")

menu()
