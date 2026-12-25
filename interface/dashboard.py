import customtkinter as ctk
from modules.system import obter_sistema
from modules.hardware import obter_cpu, obter_ram
import psutil
from modules.gpu import obter_gpus
from modules.storage import obter_disco, listar_unidades
from modules.motherboard import obter_placa_mae


ctk.set_appearance_mode("dark")


def criar_cartao(area, titulo, texto):
    cartao = ctk.CTkFrame(area, corner_radius=12)
    cartao.pack(fill="x", pady=10)

    nome_cartao = ctk.CTkLabel(cartao, text=titulo, font=("Segoe UI", 14))
    nome_cartao.pack(anchor="w", padx=20, pady=(15, 0))

    valor = ctk.CTkLabel(cartao, text=texto, font=("Segoe UI", 20, "bold"))
    valor.pack(anchor="w", padx=20, pady=(0, 15))
    return valor

def criar_barra(cartao_texto):
    barra = ctk.CTkProgressBar(cartao_texto.master, height=12)
    barra.pack(fill="x", padx=20, pady=(0, 20))
    barra.set(0)
    return barra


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


conteudo = ctk.CTkScrollableFrame(janela, fg_color="transparent")
conteudo.pack(side="left", fill="both", expand=True, padx=20, pady=20)


def limpar_tela():
    for item in conteudo.winfo_children():
        item.destroy()


cpu = obter_cpu()
gpus = ", ".join(obter_gpus())
sistema = obter_sistema()
placa_mae = obter_placa_mae()


def mostrar_overview():
    limpar_tela()
    ram = obter_ram()

    criar_cartao(conteudo, "Processador", cpu.nome)
    criar_cartao(conteudo, "Memória RAM", f"{ram.total:.1f} GB ({ram.uso}% em uso)")
    criar_cartao(conteudo, "Sistema operacional", sistema)
    criar_cartao(conteudo, "Placa de vídeo", gpus)


def mostrar_storage():
    limpar_tela()

    for unidade in listar_unidades():
        disco = obter_disco(unidade)
        usado = disco.percentual_usado()
        texto = f"{disco.livre:.1f} GB livres de {disco.total:.1f} GB ({usado:.1f}% usado)"

        valor = criar_cartao(conteudo, f"Disco {unidade}", texto)
        barra = criar_barra(valor)
        barra.set(usado / 100)


def mostrar_hardware():
    limpar_tela()

    criar_cartao(conteudo, "Placa-mãe", placa_mae)
    criar_cartao(conteudo, "Processador", cpu.nome)
    criar_cartao(conteudo, "Núcleos e threads", f"{cpu.nucleos} núcleos, {cpu.threads} threads")


def mostrar_monitoring():
    limpar_tela()
    texto_cpu = criar_cartao(conteudo, "Uso da CPU", "...")
    texto_ram = criar_cartao(conteudo, "Uso da RAM", "...")
    barra_cpu = criar_barra(texto_cpu)
    barra_ram = criar_barra(texto_ram)

    def atualizar():
        if not texto_cpu.winfo_exists():
            return

        uso_cpu = psutil.cpu_percent()
        uso_ram = obter_ram().uso

        texto_cpu.configure(text=f"{uso_cpu}%")
        texto_ram.configure(text=f"{uso_ram}%")
        barra_cpu.set(uso_cpu / 100)
        barra_ram.set(uso_ram / 100)
        janela.after(1000, atualizar)

    atualizar()


telas = {
    "System Overview": mostrar_overview,
    "Hardware": mostrar_hardware,
    "Storage": mostrar_storage,
    "Monitoring": mostrar_monitoring,
}


botoes = [item for item in menu.winfo_children() if isinstance(item, ctk.CTkButton)]


def abrir_tela(nome):
    for botao in botoes:
        if botao.cget("text") == nome:
            botao.configure(fg_color="#1f6aa5")
        else:
            botao.configure(fg_color="transparent")

    telas[nome]()


for botao in botoes:
    botao.configure(command=lambda nome=botao.cget("text"): abrir_tela(nome))


def iniciar():
        abrir_tela("System Overview")
        janela.mainloop()