from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine("sqlite:///tarefas.db")

Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()

def criar_banco():
    Base.metadata.create_all(engine)

    
