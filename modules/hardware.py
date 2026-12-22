from dataclasses import dataclass
import psutil
import wmi


GB = 1024 ** 3


@dataclass
class Memoria:
    total: float
    uso: float


@dataclass
class CPU:
    nome: str
    nucleos: int
    threads: int
    uso: float


def obter_cpu():
    processador = wmi.WMI().Win32_Processor()[0]
    return CPU(
        nome=processador.Name.strip(),
        nucleos=psutil.cpu_count(logical=False),
        threads=psutil.cpu_count(),
        uso=psutil.cpu_percent(interval=1),
    )


def obter_ram():
    memoria = psutil.virtual_memory()
    return Memoria(total=memoria.total / GB, uso=memoria.percent)