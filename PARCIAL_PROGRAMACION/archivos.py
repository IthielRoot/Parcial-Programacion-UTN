import json
import os

RUTA_ARCHIVO = "alumnos.json" 

def guardar_datos(inventario: dict) -> None:
    """
    Toma el diccionario del inventario en memoria RAM y lo vuelca
    de forma automatica e inmediata en el archivo fisico de persistencia.

    args:
        inventario (dict): El diccionario global que contiene el stock.

    returns:
        None
    """
    with open(RUTA_ARCHIVO, "w") as archivo:
        json.dump(inventario, archivo, indent=4)


def cargar_datos() -> dict:
    """
    Verifica la existencia del archivo de persistencia. Si existe, lo lee 
    y transforma el texto JSON en un diccionario activo en memoria RAM.
    Si no existe, inicializa la estructura de forma segura.

    args:
        None

    returns:
        dict: El diccionario con los datos cargados o una estructura vacia.
    """
    if not os.path.exists(RUTA_ARCHIVO):
        return {}
    
    with open(RUTA_ARCHIVO, "r") as archivo:
        inventario = json.load(archivo)
        return inventario