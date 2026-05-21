import customtkinter as ctk
from styles import *

def container_item(container, row, column, nome, descricao):
  framePedido = ctk.CTkFrame(
    container,

    width=220,
    height=140,

    fg_color="#3B3B3B"
  )

  framePedido.grid(
    row=row,
    column=column,
    padx=10,
    pady=10
  )

  framePedido.grid_propagate(False)

  # INNER CONTENT FRAME
  contentFrame = ctk.CTkFrame(
    framePedido,
    fg_color="transparent"
  )

  contentFrame.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
  )

  nomePedido = ctk.CTkLabel(
    contentFrame,
    text=nome,
    font=NORMAL_FONT
  )

  nomePedido.pack(pady=(20, 10))

  quantidade = ctk.CTkLabel(
    contentFrame,
    text=descricao
  )

  quantidade.pack()

  return contentFrame