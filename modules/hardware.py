import psutil

GB = 1024 ** 3


def obter_cpu():
    return {
        "nucleos": psutil.cpu_count(logical=False),
        "threads": psutil.cpu_count(),
        "uso": psutil.cpu_percent(interval=1),
    }


def obter_ram():
    memoria = psutil.virtual_memory()
    return {"total": memoria.total / GB, "uso": memoria.percent}