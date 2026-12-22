import wmi


def obter_gpus():
    placas = wmi.WMI().Win32_VideoController()
    return [placa.Name for placa in placas]