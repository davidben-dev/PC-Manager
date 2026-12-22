from dataclasses import dataclass
import psutil


GB = 1024 ** 3


@dataclass
class Memoria:
    total: float
    uso: float


@dataclass
class CPU:
    nucleos: int
    threads: int
    uso: float


def obter_cpu():
    return CPU(
        nucleos=psutil.cpu_count(logical=False),
        threads=psutil.cpu_count(),
        uso=psutil.cpu_percent(interval=1),
    )


def obter_ram():
    memoria = psutil.virtual_memory()
    return Memoria(total=memoria.total / GB, uso=memoria.percent)