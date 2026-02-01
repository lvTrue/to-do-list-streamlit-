from sqlalchemy import Column, Integer, Text, Boolean
from database import Base

# Models
class Tarefa(Base):
    __tablename__ = "tarefas"
    
    id = Column(Integer, primary_key=True)
    titulo = Column(Text(40), nullable=False)
    descricao = Column(Text, nullable=False)
    concluida = Column(Boolean, default=False)
    
    def __init__(self, titulo, descricao):
        self.titulo = titulo
        self.descricao = descricao
    
    # def __repr__(self):
    #     return f"{self.id} | {self.titulo} | {self.descricao} | {self.concluida}"