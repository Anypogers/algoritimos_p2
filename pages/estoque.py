import customtkinter as ctk
from pages import components
from utils.storage import change_data_quantity, get_data, add_new_data
from styles import *

def pagina_estoque(parent):

  page = ctk.CTkFrame(parent)

  title = ctk.CTkLabel(
    page,
    text="Estoque",
    font=TITLE_FONT
  )

  title.pack(pady=10)

  cadastrarEstoqueFrame = ctk.CTkFrame(
    page,
    fg_color="transparent"
  )

  cadastrarEstoqueFrame.pack(
    pady=10,
    fill="both"
  )

  listaFrame = ctk.CTkScrollableFrame(
    page,
    fg_color="transparent"
  )

  buttonCriarImpressao = ctk.CTkButton(
    cadastrarEstoqueFrame,
    text="Registrar Impressao",
    command=lambda f=listaFrame: criar_impressao(f)
  )

  buttonCriarImpressao.pack()

  listaFrame.pack(
    pady=10,
    fill="both",
    expand=True
  )

  listar_estoque(listaFrame)

  return page

def criar_impressao(listaFrame):
  dialogue = ctk.CTkInputDialog(text="Registrar Impressao", title="Nova Impressao")
  nome = dialogue.get_input()
  if nome == "" or nome == None:
    return
  
  novaImpressao = {
    "nome": nome,
    "quantidade": 1
  }

  add_new_data("estoque", novaImpressao)

  listar_estoque(listaFrame)

def listar_estoque(frame):
  for widget in frame.winfo_children():
    widget.destroy()

  listaEstoque = get_data("estoque")

  if listaEstoque == None:
    estoqueVazio = ctk.CTkLabel(
      frame,
      text="Nao tem impressoes no estoque!",
      font=TITLE_FONT
    )
    
    estoqueVazio.pack(pady=10)
    return
  
  container = ctk.CTkFrame(
    frame,
    fg_color="transparent"
  )

  container.pack(expand=True)

  for i, impressao in enumerate(listaEstoque):

    row = i // 3
    column = i % 3

    contentFrame = components.container_item(
      container=container,
      row=row,
      column=column,
      nome=impressao["nome"],
      descricao=f"Quantidade: {impressao["quantidade"]}",
    )

    buttonsFrame = ctk.CTkFrame(
      contentFrame,
      fg_color="transparent"
    )

    buttonsFrame.pack(
    )

    addButton = ctk.CTkButton(
      buttonsFrame,
      text="+1",
      width=100,
      fg_color="#3c9426",
      hover_color="#156b00",
      command=lambda p=impressao: alterar_estoque(
        p,
        1,
        frame
      )
    )

    addButton.grid(
      row=0,
      column=0,
      padx=5,
      pady=10
    )

    removeButton = ctk.CTkButton(
      buttonsFrame,
      text="-1",
      width=100,
      fg_color="#cc4444",
      hover_color="#aa3333",
      command=lambda i=impressao: alterar_estoque(
        i,
        -1,
        frame
      )
    )

    removeButton.grid(
      row=0,
      column=1,
      padx=5,
      pady=10
    )

def alterar_estoque(impressao, quantidade, frame):
  change_data_quantity("estoque", impressao, quantidade)

  listar_estoque(frame)