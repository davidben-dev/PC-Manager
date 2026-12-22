import platform


def obter_sistema():
    return f"{platform.system()} {platform.release()}"