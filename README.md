# PC Manager

Painel para Windows que reúne informações de hardware, armazenamento e uso em tempo real.

![Visão geral](assets/overview.png)
![Monitoramento](assets/monitoring.png)

## Funcionalidades
- Visão geral do sistema
- Informações de placa-mãe, processador e placa de vídeo
- Uso de todos os discos
- Monitoramento de CPU e RAM em tempo real

## Tecnologias
Python, CustomTkinter, psutil, WMI e PyInstaller

## Como executar
```
py -3.14 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

## O que aprendi
- Organizar o código em módulos, funções e classes
- Tratar erros e evitar travamentos na interface
- Versionar o projeto com Git e GitHub

## Próximos passos
- Temperaturas e uso da GPU
- Gráficos de histórico