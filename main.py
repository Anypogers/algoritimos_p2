import customtkinter as ctk

import pages
from styles import *

# -----------------------------
# APP CONFIG
# -----------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.geometry("1280x720 ")
app.title("Armazem I3D")

# -----------------------------
# MAIN LAYOUT
# -----------------------------

sidebar = ctk.CTkFrame(
  app,
  width=200
)

sidebar.pack(
  side="left",
  fill="y"
)

sidebar.pack_propagate(False)

content = ctk.CTkFrame(app)

content.pack(
  side="right",
  fill="both",
  expand=True
)

# -----------------------------
# CREATE PAGES
# -----------------------------

pageList = {
  "pedidos": pages.pagina_pedidos(content),
  "estoque": pages.pagina_estoque(content),
  "filamento": pages.pagina_filamento(content),
}

# -----------------------------
# PAGE SWITCHING
# -----------------------------


def show_page(page_name):
  for page in pageList.values():
    page.pack_forget()

  pageList[page_name].pack(fill="both", expand=True)


# -----------------------------
# SIDEBAR
# -----------------------------

title = ctk.CTkLabel(
  sidebar,
  text="Armazem\nI3D",
  font=("JetBrains Mono", 24, "bold")
)

title.pack(
  pady=20
)

home_button = ctk.CTkButton(
  sidebar,
  text="Pedidos",
  command=lambda: show_page("pedidos")
)

home_button.pack(
  fill="x",
  padx=10,
  pady=5
)

settings_button = ctk.CTkButton(
  sidebar,
  text="Estoque",
  command=lambda: show_page("estoque")
)

settings_button.pack(
  fill="x",
  padx=10,
  pady=5
)

about_button = ctk.CTkButton(
  sidebar,
  text="Filamento",
  command=lambda: show_page("filamento")
)

about_button.pack(
  fill="x",
  padx=10,
  pady=5
)

# -----------------------------
# START PAGE
# -----------------------------

show_page("pedidos")

app.wm_attributes('-zoomed', True)
app.mainloop()
