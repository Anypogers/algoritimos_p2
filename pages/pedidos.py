import customtkinter as ctk
from pages import components
from utils.storage import change_data_quantity, get_data, add_new_data
from styles import *

def pagina_pedidos(parent):

  page = ctk.CTkFrame(parent)

  title = ctk.CTkLabel(
    page,
    text="Pedidos",
    font=TITLE_FONT
  )

  title.pack(pady=10)
  
  cadastrarPedidoFrame = ctk.CTkFrame(
    page,
    fg_color="transparent"
  )

  cadastrarPedidoFrame.pack(
    pady=10,
    fill="both"
  )

  listaFrame = ctk.CTkScrollableFrame(
    page,
    fg_color="transparent"
  )

  buttonCriarPedido = ctk.CTkButton(
    cadastrarPedidoFrame,
    text="Cadastrar Pedido",
    command=lambda f=listaFrame: criar_pedido(f)
  )

  buttonCriarPedido.pack()

  listaFrame.pack(
    pady=10,
    fill="both",
    expand=True
  )

  listar_pedidos(listaFrame)

  return page

def criar_pedido(listaFrame):
  dialogue = ctk.CTkInputDialog(text="Cadastrar novo pedido", title="Novo Pedido")
  nome = dialogue.get_input()
  if nome == "" or nome == None:
    return
  
  novoPedido = {
    "nome": nome,
    "quantidade": 1
  }

  add_new_data("pedidos", novoPedido)

  listar_pedidos(listaFrame)

def listar_pedidos(frame):

  for widget in frame.winfo_children():
    widget.destroy()

  listaPedidos = get_data("pedidos")

  if listaPedidos == None:
    semPedidos = ctk.CTkLabel(
      frame,
      text="Nao tem pedidos agendados!",
      font=TITLE_FONT
    )
    
    semPedidos.pack(pady=10)
    return
  
  container = ctk.CTkFrame(
    frame,
    fg_color="transparent"
  )

  container.pack(expand=True)

  for i, pedido in enumerate(listaPedidos):

    row = i // 3
    column = i % 3

    contentFrame = components.container_item(
      container=container,
      row=row,
      column=column,
      nome=pedido["nome"],
      descricao=f"Quanttidade: {pedido["quantidade"]}"
    )
    
    buttonsFrame = ctk.CTkFrame(
      contentFrame,
      fg_color="transparent"
    )

    buttonsFrame.pack()

    addButton = ctk.CTkButton(
      buttonsFrame,
      text="+1",
      width=100,
      fg_color="#3c9426",
      hover_color="#156b00",
      command=lambda p=pedido: alterar_pedido(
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
      command=lambda p=pedido: alterar_pedido(
        p,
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

def alterar_pedido(pedido, quantidade, frame):
  change_data_quantity("pedidos", pedido, quantidade)

  listar_pedidos(frame)