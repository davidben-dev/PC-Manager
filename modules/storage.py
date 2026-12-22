from dataclasses import dataclass

import psutil

GB = 1024 ** 3


@dataclass
class Disco:
    total: float
    livre: float

    def percentual_usado(self):
        return (self.total - self.livre) / self.total * 100


def obter_disco(caminho="C:\\"):
    uso = psutil.disk_usage(caminho)
    return Disco(total=uso.total / GB, livre=uso.free / GB)