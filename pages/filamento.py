import customtkinter as ctk
from pages import components
from utils.storage import change_data_quantity, get_data, add_new_data
from styles import *

quantityMultiplier : int = 1

def pagina_filamento(parent):
  page = ctk.CTkFrame(parent)

  title = ctk.CTkLabel(
    page,
    text="Filamento",
    font=TITLE_FONT
  )

  title.pack(pady=10)

  cadastrarFilamentoFrame = ctk.CTkFrame(
    page,
    fg_color="transparent"
  )

  cadastrarFilamentoFrame.pack(
    pady=10,
    fill="both"
  )

  listaFrame = ctk.CTkScrollableFrame(
    page,
    fg_color="transparent"
  )

  buttonCriarFilamento = ctk.CTkButton(
    cadastrarFilamentoFrame,
    text="Registrar Filamento",
    command=lambda f=listaFrame: criar_filamento(f)
  )

  buttonCriarFilamento.pack()

  quantidadeMultiplierFrame = ctk.CTkFrame(
    cadastrarFilamentoFrame,
    fg_color="transparent"
  )

  quantidadeMultiplierFrame.pack(pady=10)

  for i, mult in enumerate([100, 10, 1]):
    quantidadeMultiplierButton = ctk.CTkButton(
      quantidadeMultiplierFrame,
      text=f"*{mult}",
      width=100,
      fg_color="#cc4444",
      hover_color="#aa3333",
      command=lambda f=listaFrame,m=mult:setQuantityMultiplier(
        m,
        f
      )
    )
    
    quantidadeMultiplierButton.grid(
      row=0,
      column=i
    )

  listaFrame.pack(
    pady=10,
    fill="both",
    expand=True
  )

  listar_filamentos(listaFrame)

  return page

def criar_filamento(listaFrame):
  dialogue = ctk.CTkInputDialog(text="Registrar filamento", title="Novo Filamento")
  nome = dialogue.get_input()
  if nome == "" or nome == None:
    return
  
  novoFilamento = {
    "nome": nome,
    "quantidade": 1
  }

  add_new_data("filamentos", novoFilamento)

  listar_filamentos(listaFrame)

def listar_filamentos(frame):
  for widget in frame.winfo_children():
    widget.destroy()

  listaFilamentos = get_data("filamentos")

  if listaFilamentos == None:
    semFilamentos = ctk.CTkLabel(
      frame,
      text="Nao tem filamento registrado!",
      font=TITLE_FONT
    )
    
    semFilamentos.pack(pady=10)
    return
  
  container = ctk.CTkFrame(
    frame,
    fg_color="transparent"
  )

  container.pack(expand=True)

  for i, filamento in enumerate(listaFilamentos):

    row = i // 3
    column = i % 3

    contentFrame = components.container_item(
      container=container,
      row=row,
      column=column,
      nome=filamento["nome"],
      descricao=f"Centimetros: {filamento["quantidade"]}"
    )

    buttonsFrame = ctk.CTkFrame(
      contentFrame,
      fg_color="transparent"
    )

    buttonsFrame.pack(
    )

    addButton = ctk.CTkButton(
      buttonsFrame,
      text=f"+{1*quantityMultiplier}",
      width=100,
      fg_color="#3c9426",
      hover_color="#156b00",
      command=lambda p=filamento: alterar_filamento(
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
      text=f"-{1*quantityMultiplier}",
      width=100,
      fg_color="#cc4444",
      hover_color="#aa3333",
      command=lambda f=filamento: alterar_filamento(
        f,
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

def setQuantityMultiplier(mult : int, frame : ctk.CTkScrollableFrame) -> None:
  global quantityMultiplier
  
  quantityMultiplier = mult
  listar_filamentos(frame)

def alterar_filamento(filamento : dict, quantidade : int, frame : ctk.CTkScrollableFrame) -> None:
  change_data_quantity("filamentos", filamento, quantidade * quantityMultiplier)

  listar_filamentos(frame)