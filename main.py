from database import engine, Base
from models import Tarefa
from tarefas import add_tarefa, exibir_tarefas, editar_tarefa, deletar_tarefa, concluir_tarefa

# Criação do banco
# Base.metadata.create_all(engine)

# ================================================================================

# Inserindo os dados
# titulo = input("Digite o título da tarefa: ").lower()
# descricao = input("Digite a descrição da sua tarefa:").lower()

# ================================================================================

# Adicionando as tarefas
# add_tarefa(titulo, descricao)

# ================================================================================

# Exibindo as tarefas
exibir_tarefas()

# ================================================================================

# Editando uma tarefa
# id_tarefa = int(input("Digite o id da tarefa: "))

# new_titulo = input("Digite o novo titulo: ").lower()
# new_descricao = input("Digite a nova descricao: ").lower()
    
# editar_tarefa(id_tarefa, new_descricao, new_descricao)

# ================================================================================

# Deletando uma tarefa
# id_tarefa = int(input("Digite o id da tarefa para excluir: "))

# deletar_tarefa(id_tarefa)

# Concluir tarefa
concluir_tarefa(2)