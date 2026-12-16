import json
import os

RUTA_ARCHIVO = "datos/taller.json"

def cargar_datos():
    # Si la carpeta 'datos' no existe, la crea automáticamente
    if not os.path.exists("datos"):
        os.makedirs("datos")
        
    # Si el archivo JSON no existe aún, devuelve la estructura vacía
    if not os.path.exists(RUTA_ARCHIVO):
        return {
            "clientes": [],
            "motos": [],
            "ordenes": []
        }
        
    # Si existe, lee el archivo y lo convierte a diccionario de Python
    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def guardar_datos(datos):
    if not os.path.exists("datos"):
        os.makedirs("datos")
        
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)