import customtkinter as ctk

ctk.set_appearance_mode("dark")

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

janela.mainloop()