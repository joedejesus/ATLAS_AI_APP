"""Este módulo gestiona la persistencia y consulta del historial."""

import json
import os
import tempfile
from datetime import datetime


def _guardar_json_atomico(ruta, datos):
    temporal = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=os.path.dirname(ruta), delete=False
        ) as archivo:
            temporal = archivo.name
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
            archivo.flush()
            os.fsync(archivo.fileno())
        os.replace(temporal, ruta)
        temporal = None
    finally:
        if temporal is not None:
            try:
                os.unlink(temporal)
            except FileNotFoundError:
                pass


def cargar_historial():
    with open("data/historial.json", "r", encoding="utf-8") as archivo:
        historial = json.load(archivo)
    if not isinstance(historial, dict):
        raise ValueError("El archivo debe contener un objeto JSON.")
    if any(
        not isinstance(conversaciones, list)
        or any(not isinstance(conversacion, dict) for conversacion in conversaciones)
        for conversaciones in historial.values()
    ):
        raise ValueError("El historial debe contener listas de conversaciones.")
    return historial


def guardar_historial(historial):
    _guardar_json_atomico("data/historial.json", historial)


def obtener_historial_modelo(hf_id):
    historial = cargar_historial()
    return historial.get(hf_id, [])


def registrar_conversacion(hf_id, pregunta, respuesta, tiempo, max_new_tokens):
    historial = cargar_historial()

    if hf_id not in historial:
        historial[hf_id] = []

    historial[hf_id].append({
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "pregunta": pregunta,
        "respuesta": respuesta,
        "tiempo": tiempo,
        "max_new_tokens": max_new_tokens
    })

    guardar_historial(historial)


def eliminar_historial_modelo(hf_id):
    historial = cargar_historial()

    if hf_id in historial:
        del historial[hf_id]
        guardar_historial(historial)


def restaurar_historial():
    guardar_historial({})

