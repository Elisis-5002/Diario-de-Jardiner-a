from pathlib import Path
from dotenv import load_dotenv
import os
import requests

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("PERENUAL_API_KEY")

def buscar_planta(nombre):

    url = "https://perenual.com/api/species-list"

    parametros = {
        "key": API_KEY,
        "q": nombre
    }

    respuesta = requests.get(
        url,
        params=parametros
    )

    datos = respuesta.json()

    resultados = []

    for planta in datos["data"]:

        resultados.append({

            "api_ref_id": planta["id"],

            "nombre_comun": planta["common_name"],

            "nombre_cientifico": (
                planta["scientific_name"][0]
                if planta["scientific_name"]
                else None
            ),

            "imagen": (
                planta.get("default_image") or {}
            ).get("thumbnail")
        })

    print(resultados)
    return resultados
    
def obtener_detalles(id_especie):
    url = f"https://perenual.com/api/v2/species/details/{id_especie}?key={API_KEY}"
    

    parametros = {
        "key": API_KEY
    }

    respuesta = requests.get(
        url,
        params=parametros
    )

    print("Código:", respuesta.status_code)

    return respuesta.json()