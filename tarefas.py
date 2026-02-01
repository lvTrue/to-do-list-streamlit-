from database import session
from models import Tarefa


# Função para adicionar uma tarefa
def add_tarefa(titulo, descricao):
    try:
        tarefa = Tarefa(titulo, descricao)
        session.add(tarefa)
        session.commit()
        
        print("Tarefa adicionada com sucesso!")
    except:
        print("Ocorreu um erro!")
   
# Função para listar as tarefas  
def listar_tarefas():
        return session.query(Tarefa).all()
    
# Função para exibir as tarefas
def exibir_tarefas():
    try:
        tarefas = listar_tarefas()
        
        for tarefa in tarefas:
            print(tarefa)
    except:
        print("Ocorreu um erro!")
        
# Função para editar as tarefas
def editar_tarefa(id, new_titulo, new_descricao):
    tarefa = session.query(Tarefa).filter_by(id=id).first()
    
    if tarefa:
        tarefa.titulo = new_titulo
        tarefa.descricao = new_descricao
        session.commit()
        
        print("Tarefa editada com sucesso!")
    else:
        print("Tarefa não encontrada")
        
# Função para deletar uma tarefa
def deletar_tarefa(id):
    tarefa = session.query(Tarefa).filter_by(id=id).first()
    
    if tarefa:
        session.delete(tarefa)
        session.commit()
        
        print("Tarefa excluída com sucesso!")
    else:
        print("Tarefa não encontarda!")
    

def concluir_tarefa(id):
    tarefa = session.query(Tarefa).filter_by(id=id).first()
    
    if tarefa:
        tarefa.concluida = True
        session.commit()

        print("Tarefa concluída com sucesso!")
    else:
        print("Tarefa não encontarda!")