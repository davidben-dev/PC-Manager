import wmi
  

def obter_gpus():
    try:
        placas = wmi.WMI().Win32_VideoController()
        return [placa.Name for placa in placas]
    except Exception:
        return ["Não disponível"]