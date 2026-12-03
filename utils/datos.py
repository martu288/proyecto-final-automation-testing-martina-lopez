import json
from pathlib import Path

# Ruta a la carpeta data/ (sube un nivel desde utils/)
CARPETA_DATOS = Path(__file__).parent.parent / "data"


def leer_json(nombre_archivo):
    # Leer un archivo JSON de la carpeta data/ y devolver su contenido
    ruta = CARPETA_DATOS / nombre_archivo
    with open(ruta, encoding="utf-8") as archivo:
        return json.load(archivo)