import customtkinter as ctk

ctk.set_appearance_mode("dark")


def criar_cartao(area, titulo, texto):
    cartao = ctk.CTkFrame(area, corner_radius=12)
    cartao.pack(fill="x", pady=10)

    nome_cartao = ctk.CTkLabel(cartao, text=titulo, font=("Segoe UI", 14))
    nome_cartao.pack(anchor="w", padx=20, pady=(15, 0))

    valor = ctk.CTkLabel(cartao, text=texto, font=("Segoe UI", 20, "bold"))
    valor.pack(anchor="w", padx=20, pady=(0, 15))


janela = ctk.CTk()
janela.title("PC Manager")
janela.geometry("900x550")

menu = ctk.CTkFrame(janela, width=200, corner_radius=0)
menu.pack(side="left", fill="y")

logo = ctk.CTkLabel(menu, text="PC Manager", font=("Segoe UI", 22, "bold"))
logo.pack(padx=20, pady=30)

for area in ["System Overview", "Hardware", "Storage", "Monitoring"]:
    botao = ctk.CTkButton(menu, text=area)
    botao.pack(padx=20, pady=8)

conteudo = ctk.CTkFrame(janela, fg_color="transparent")
conteudo.pack(side="left", fill="both", expand=True, padx=20, pady=20)

criar_cartao(conteudo, "Processador", "Nome do processador")
criar_cartao(conteudo, "Memória RAM", "0 GB")

janela.mainloop()