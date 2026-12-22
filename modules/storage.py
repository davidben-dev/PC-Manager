import psutil

GB = 1024 ** 3


def obter_disco(caminho="C:\\"):
    disco = psutil.disk_usage(caminho)
    return {"total": disco.total / GB, "livre": disco.free / GB}