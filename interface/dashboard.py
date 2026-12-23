import customtkinter as ctk

ctk.set_appearance_mode("dark")

janela = ctk.CTk()
janela.title("PC Manager")
janela.geometry("900x550")

titulo = ctk.CTkLabel(janela, text="PC Manager", font=("Segoe UI", 28, "bold"))
titulo.pack(pady=30)

janela.mainloop()