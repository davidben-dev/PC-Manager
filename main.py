import platform
import psutil

memoria = psutil.virtual_memory()
disco = psutil.disk_usage("C:\\")

gb = 1024 ** 3

print("=== PC Manager ===")
print(f"Sistema: {platform.system()} {platform.release()}")
print(f"Núcleos físicos: {psutil.cpu_count(logical=False)}")
print(f"Threads: {psutil.cpu_count()}")
print(f"Uso da CPU: {psutil.cpu_percent(interval=1)}%")
print(f"RAM total: {memoria.total / gb:.1f} GB")
print(f"RAM em uso: {memoria.percent}%")
print(f"Disco C total: {disco.total / gb:.1f} GB")
print(f"Disco C livre: {disco.free / gb:.1f} GB")