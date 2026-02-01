import streamlit as st

from tarefas import *
from database import criar_banco

criar_banco()

# Interface

# Menu lateral ou sidebar
side_bar = st.sidebar.selectbox(
    "Opções",
    ["Adicionar tarefas", "Lista de tarefas"]
)

if side_bar == "Adicionar tarefas":
    st.title("TO-DO List")

    # Form para entrada de dado
    with st.form("Form para tarefas"):
        # Inputs
        titulo = st.text_input("título:")
        descricao = st.text_area("Descrição:")
        
        # Botao para salvar
        botao = st.form_submit_button("Salvar", key="btn_salvar")
        
    # Inserção dos dados no banco
    if botao:
        if titulo and descricao:
            add_tarefa(titulo, descricao)
            st.success("Tarefa adicionada com sucesso! Acesse a lsita")
        else:
            st.warning("Preencha os campos!")
            
if side_bar == "Lista de tarefas":
    st.title("Lista das tarefas")
    
    tarefas = listar_tarefas()
    
    # Litar as tarefas
    for t in tarefas:
        # Colunas
        col_id, col_titulo, col_desc, col_concluida = st.columns([1, 1, 2, 1])
        
        with col_id:
             with st.container(border=True):
                st.write("ID")
                st.write(t.id)
                
        with col_titulo:
             with st.container(border=True):
                st.write("TÍTULO")
                st.write(t.titulo)
                
        with col_desc:
             with st.container(border=True):
                st.write("DESCRIÇÃO")
                st.write(t.descricao)
                
        with col_concluida:
             with st.container(border=True):
                st.write("CONCLUÍDA")
                st.write("Concluída" if t.concluida else "Pendente")
                
    st.divider()        
                
     # Abas
    aba_editar, aba_remover, aba_concluir = st.tabs(["Editar", "Remover", "Concluir"])

    # Abas com as opções
    with aba_editar:
        st.subheader("Editar tarefa:")
        
        id_editar = st.number_input("ID da tarefa:", value=1, step=1, min_value=0, key="id_editar")
        novo_titulo = st.text_input("Título", key="novo_titulo")
        nova_descricao = st.text_input("Descrição", key="nova_descricao")
        
        botao_editar = st.button("Editar", key="btn_editar")
        
        if botao_editar:
            if id_editar and novo_titulo:
                editar_tarefa(id_editar, novo_titulo, nova_descricao)
                st.rerun()
                st.success("Tarefa editada com sucesso!")
            else:
                st.error("Informe um ID válido e um título")
        
    with aba_remover:
        st.subheader("Remover tarefa:")
        
        id_remover = st.number_input("ID da tarefa:", value=1, step=1, min_value=0, key="id_remover")
        
        botao_remover = st.button("Remover", key="btn_remover")
        
        if botao_remover:
            if id_remover:
                deletar_tarefa(id_remover)
                st.rerun()
                st.success("Tarefa removida com sucesso!")
            else:
                st.error("Tarefa não encontarda")
                
    with aba_concluir:
        st.subheader("Concluir tarefa:")
        
        id_concluir = st.number_input("ID da tarefa:", value=1, step=1, min_value=0, key="id_concluir")
        
        botao_concluir = st.button("Concluir", key="btn_concluir")
        
        if botao_concluir:
            if id_concluir:
                concluir_tarefa(id_concluir)
                st.rerun()
                st.success("Tarefa marcada como concluída com sucesso!")
            else:
                st.error("Tarefa não encontarda")
                
                