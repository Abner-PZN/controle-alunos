# 📘 Sistema de Cadastro de Alunos

Este projeto é um sistema simples de **cadastro de alunos** desenvolvido em **Python** com banco de dados **SQLite**.  
Ele permite inserir, listar, atualizar, excluir e gerar relatórios de alunos por curso.

---

## 🚀 Funcionalidades
- Inserir alunos com **nome, idade e curso**  
- Validar idade (não permite valores negativos)  
- Listar todos os alunos cadastrados  
- Atualizar dados de um aluno existente  
- Excluir aluno com **confirmação antes da remoção**  
- Gerar relatório de alunos filtrando por curso  

---

## 🛠️ Tecnologias utilizadas
- **Python 3**  
- **SQLite3** (banco de dados embutido no Python, não precisa instalar nada)  

---

## 📂 Estrutura do projeto

projeto/
│── escola.db           # Banco de dados SQLite (criado automaticamente)
│── cadastro_alunos.py  # Código principal do sistema
│── README.md           # Documentação do projeto

---

## ▶️ Como executar
1. Certifique-se de ter o **Python 3** instalado.  
2. Clone ou baixe este projeto.  
3. Abra o terminal (ou o terminal integrado do VS Code).  
4. Execute o programa com:
   ```bash
   python cadastro_alunos.py
5. Use o menu interativo para navegar pelas opções.

## 📊 Exemplo de uso

# Inserindo aluno:

Digite o nome do aluno: Maria
Digite a idade do aluno: 20
Digite o curso do aluno: Engenharia
Aluno adicionado com sucesso!

# Relatório por curso:

Digite o nome do curso: Engenharia

Alunos do curso Engenharia ---
(1, 'Maria', 20, 'Engenharia')

## 🔮 Próximos passos (ideias de melhoria)

-Exibir relatórios em formato de tabela com a biblioteca tabulate
-Exportar relatórios para CSV/Excel
-Criar uma interface gráfica com Tkinter ou PyQt
-Transformar em uma API web usando Flask ou FastAPI

## 📌 Autor
Projeto desenvolvido por Abner como prática de Python e banco de dados.
