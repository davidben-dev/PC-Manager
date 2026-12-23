from modules.system import obter_sistema
from modules.hardware import obter_cpu, obter_ram
from modules.storage import obter_disco
from modules.gpu import obter_gpus
from modules.motherboard import obter_placa_mae

def mostrar_titulo(titulo):
    print()
    print(f"--- {titulo} ---")

cpu = obter_cpu()
ram = obter_ram()
disco = obter_disco()

print("=== PC Manager ===")

mostrar_titulo("SISTEMA")
print(f"Sistema: {obter_sistema()}")

mostrar_titulo("HARDWARE")
print(f"Placa-mãe: {obter_placa_mae()}")
print(f"Processador: {cpu.nome}")
print(f"CPU: {cpu.nucleos} núcleos, {cpu.threads} threads, {cpu.uso}% em uso")
for nome in obter_gpus():
    print(f"GPU: {nome}")
print(f"RAM: {ram.total:.1f} GB, {ram.uso}% em uso")

mostrar_titulo("ARMAZENAMENTO")
print(f"Disco C: {disco.livre:.1f} GB livres de {disco.total:.1f} GB")
print(f"Disco C usado: {disco.percentual_usado():.1f}%")