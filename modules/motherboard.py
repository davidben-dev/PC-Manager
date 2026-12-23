import wmi


def obter_placa_mae():
    placa = wmi.WMI().Win32_BaseBoard()[0]
    return f"{placa.Manufacturer} {placa.Product}"