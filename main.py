from modules.system import obter_sistema
from modules.hardware import obter_cpu, obter_ram
from modules.storage import obter_disco

cpu = obter_cpu()
ram = obter_ram()
disco = obter_disco()

print("=== PC Manager ===")
print(f"Sistema: {obter_sistema()}")
print(f"CPU: {cpu['nucleos']} núcleos, {cpu['threads']} threads, {cpu['uso']}% em uso")
print(f"RAM: {ram['total']:.1f} GB, {ram['uso']}% em uso")
print(f"Disco C: {disco.livre:.1f} GB livres de {disco.total:.1f} GB")
print(f"Disco C usado: {disco.percentual_usado():.1f}%")