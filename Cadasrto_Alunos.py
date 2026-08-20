import sqlite3

# Conectar ao banco (se não existir, será criado)
conexão = sqlite3.connect('escola.db')
cursor = conexão.cursor()

# Criar tabela de alunos (se não existir)
cursor.execute('''
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER NOT NULL,
    curso TEXT NOT NULL
)
''')

conexão.commit()
conexão.close()

# Função para inserir aluno
def inserir_aluno(nome, idade, curso):
    # Validação: não permitir idade negativa
    while idade < 0:
        print("Erro: idade não pode ser negativa. Por favor, insira uma idade válida.")
        idade = int(input("Digite a idade do aluno: "))
    conexão = sqlite3.connect('escola.db')
    cursor = conexão.cursor()
    cursor.execute("INSERT INTO alunos (nome, idade, curso) VALUES (?, ?, ?)", (nome, idade, curso))
    conexão.commit()
    conexão.close()

# Função para listar todos os alunos
def listar_alunos():
    conexão = sqlite3.connect('escola.db')
    cursor = conexão.cursor()
    cursor.execute("SELECT * FROM alunos")
    for aluno in cursor.fetchall():
        print(aluno)  # Mostra cada aluno como tupla (id, nome, idade, curso)
    conexão.close()

# Função para atualizar dados de um aluno
def atualizar_aluno(id, nome, idade, curso):
    # Validação: não permitir idade negativa
    while idade < 0:
        print("Erro: idade não pode ser negativa. Por favor, insira uma idade válida.")
        idade = int(input("Digite a nova idade do aluno: "))
    conexão = sqlite3.connect('escola.db')
    cursor = conexão.cursor()
    cursor.execute("UPDATE alunos SET nome = ?, idade = ?, curso = ? WHERE id = ?", (nome, idade, curso, id))
    conexão.commit()
    conexão.close()

# Função para excluir aluno
def excluir_aluno(id):
    if id <= 0:
        print("ID inválido. Por favor, insira um ID válido.")
        return
    conexão = sqlite3.connect('escola.db')
    cursor = conexão.cursor()
    cursor.execute("DELETE FROM alunos WHERE id = ?", (id,))
    conexão.commit()
    conexão.close()

# Função para relatório por curso
def relatorio_por_curso(curso):
    conexão = sqlite3.connect('escola.db')
    cursor = conexão.cursor()
    cursor.execute("SELECT * FROM alunos WHERE LOWER(curso) = LOWER(?)", (curso.strip(),))
    alunos = cursor.fetchall()
    if alunos:
        print(f"\nAlunos do curso {curso} ---")
        for aluno in alunos:
            print(aluno)
    else:
        print(f"\nNenhum aluno encontrado no curso {curso}.")
    conexão.close()    

# Menu principal
while True:
    print("\n--- Sistema de cadastro de alunos ---")
    print("1 - inserir aluno")
    print("2 - listar alunos")
    print("3 - atualizar aluno")
    print("4 - excluir aluno")
    print("5 - relatorio por curso")
    print("6 - sair")

    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        nome = input("Digite o nome do aluno:  ")
        idade = int(input("Digite a idade do aluno: "))
        curso = input("Digite o curso do aluno: ")
        inserir_aluno(nome, idade, curso)
        print("Aluno adicionado com sucesso!")

    elif opcao == '2':
        print("\nLista de alunos:")
        listar_alunos()
    
    elif opcao == '3':
        id = int(input("Digite o ID do aluno a ser atualizado: "))
        nome = input("Digite o novo nome do aluno: ")
        idade = int(input("Digite a nova idade do aluno: "))
        curso = input("Digite o novo curso do aluno: ")
        atualizar_aluno(id, nome, idade, curso)
        print("Aluno atualizado com sucesso!")

    elif opcao == '4':
        id = int(input("Digite o ID do aluno a ser excluído: "))
        confirmar = input(f"Tem certeza que deseja excluir o aluno com ID {id}? (s/n): ")
        if confirmar.lower() == 's':
            excluir_aluno(id)
            print("Aluno excluído com sucesso!")
        else:
            print("Operação cancelada.")

    elif opcao == '5':
        curso = input("Digite o nome do curso: ")
        relatorio_por_curso(curso)  # Aqui agora passa o curso corretamente

    elif opcao == '6':
        print("Saindo do sistema...")
        break
    
    else:
        print("Opção inválida. Tente novamente.")
