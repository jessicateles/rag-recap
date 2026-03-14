import os
import shutil

pasta = r"C:\Users\jessi\OneDrive\RECAP_DOCUMENTOS"

regras = {
    "CONTRATO": "CONTRATO",
    "CRONOGRAMA": "PLANEJAMENTO",
    "EAP": "PLANEJAMENTO",
    "PLANEJAMENTO": "PLANEJAMENTO",
    "CIV": "CIVIL",
    "CIVIL": "CIVIL",
    "ELE": "ELETRICA",
    "ELETRICA": "ELETRICA",
    "HVAC": "HVAC",
    "HID": "CIVIL",
    "SPDA": "ELETRICA",
    "SDAI": "SEGURANCA",
    "SPCI": "SEGURANCA",
    "MD_": "MEMORIAIS",
    "MEMORIAL": "MEMORIAIS",
    "DE-": "PROJETOS",
    "LD-": "PROJETOS",
    "LI-": "PROJETOS",
}

for arquivo in os.listdir(pasta):

    caminho = os.path.join(pasta, arquivo)

    if os.path.isfile(caminho):

        for chave, destino in regras.items():

            if chave in arquivo.upper():

                pasta_destino = os.path.join(pasta, destino)

                os.makedirs(pasta_destino, exist_ok=True)

                shutil.move(caminho, os.path.join(pasta_destino, arquivo))

                print(f"{arquivo} → {destino}")

                break