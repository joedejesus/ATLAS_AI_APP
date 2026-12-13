"""Este módulo gestiona la configuración, las fichas y la coherencia de los datos."""

import json
import os
import shutil
import stat
import tempfile
from datetime import datetime
from pathlib import Path

from huggingface_hub.utils import validate_repo_id
from historial import cargar_historial, eliminar_historial_modelo


LONGITUDES_RESPUESTA = (
    ("Corta", 128),
    ("Normal", 300),
    ("Larga", 512),
    ("Muy larga", 1024),
)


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


def cargar_config():
    with open("data/config.json", "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_config(config):
    _guardar_json_atomico("data/config.json", config)


def obtener_informacion():
    with open("data/info.json", "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def obtener_modelos():
    config = cargar_config()
    return config["modelos"]


def cargar_fichas():
    with open("data/fichas.json", "r", encoding="utf-8") as archivo:
        fichas = json.load(archivo)
    if not isinstance(fichas, dict) or any(
        not isinstance(ficha, dict) for ficha in fichas.values()
    ):
        raise ValueError("El archivo de fichas debe contener un objeto de fichas.")
    return fichas


def guardar_fichas(fichas):
    _guardar_json_atomico("data/fichas.json", fichas)


def crear_ficha_modelo(hf_id):
    fichas = cargar_fichas()
    nombre = hf_id.split("/")[-1]

    nombre = nombre.replace("-instruct", "")
    nombre = nombre.replace("-Instruct", "")
    nombre = nombre.replace("-", " ")

    fichas[hf_id] = {
        "nombre": nombre,
        "hf_id": hf_id,
        "fecha_descarga": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    guardar_fichas(fichas)


def eliminar_ficha_modelo(hf_id):
    fichas = cargar_fichas()

    if hf_id in fichas:
        del fichas[hf_id]
        guardar_fichas(fichas)


def obtener_ficha_modelo(hf_id):
    fichas = cargar_fichas()
    return fichas.get(hf_id)


def obtener_fichas():
    return cargar_fichas()


def obtener_modelo_activo():
    modelos = obtener_modelos()
    return modelos["activo"]


def obtener_modelos_descargados():
    modelos = obtener_modelos()
    return modelos["descargados"]


def obtener_modelos_recomendados():
    modelos = obtener_modelos()
    return modelos["recomendados"]


def obtener_nombre_carpeta(hf_id):
    return hf_id.replace("/", "__")


def obtener_ruta_modelo(hf_id):
    nombre_carpeta = obtener_nombre_carpeta(hf_id)
    return f"./models/{nombre_carpeta}"


def validar_ruta_modelo(hf_id):
    validate_repo_id(hf_id)
    ruta_relativa = Path(obtener_ruta_modelo(hf_id))
    if ruta_relativa.parent != Path("models"):
        raise ValueError("La ruta del modelo no está dentro de models.")
    raiz_modelos = Path.cwd() / "models"
    if raiz_modelos.resolve() != raiz_modelos:
        raise OSError("La carpeta models apunta fuera de su ubicación.")
    ruta_modelo = raiz_modelos / ruta_relativa.name
    if ruta_modelo.resolve() != ruta_modelo:
        raise OSError("La carpeta del modelo apunta fuera de su ubicación.")
    return ruta_modelo


def obtener_ruta_modelo_activo():
    return obtener_ruta_modelo(obtener_modelo_activo())


def obtener_max_new_tokens():
    config = cargar_config()
    return config["max_new_tokens"]


def cambiar_max_new_tokens(valor):
    if type(valor) is not int or valor <= 0:
        raise ValueError("La longitud máxima debe ser un número entero positivo.")
    config = cargar_config()
    config["max_new_tokens"] = valor
    guardar_config(config)


def comprobar_coherencia():
    modelos = obtener_modelos()
    descargados = modelos["descargados"]
    activo = modelos["activo"]
    avisos = []

    def leer_datos(lector, tipo_error):
        try:
            datos = lector()
        except (OSError, ValueError) as error:
            avisos.append((tipo_error, str(error)))
            return None

        if not isinstance(datos, dict):
            avisos.append((tipo_error, "El archivo debe contener un objeto JSON."))
            return None
        return datos

    fichas = leer_datos(obtener_fichas, "error_fichas")
    historial = leer_datos(cargar_historial, "error_historial")

    identificadores = list(descargados)
    if activo:
        identificadores.append(activo)
    if fichas is not None:
        identificadores.extend(fichas)
    if historial is not None:
        identificadores.extend(historial)

    presencia_modelos = {}
    for hf_id in dict.fromkeys(identificadores):
        ruta = obtener_ruta_modelo(hf_id)
        try:
            presencia_modelos[hf_id] = stat.S_ISDIR(os.stat(ruta).st_mode)
        except (FileNotFoundError, NotADirectoryError):
            presencia_modelos[hf_id] = False
        except OSError as error:
            presencia_modelos[hf_id] = None
            avisos.append(("error_disco", f"{hf_id}: {error}"))

    for hf_id in dict.fromkeys(descargados):
        if presencia_modelos[hf_id] is False:
            avisos.append(("modelo_registrado", hf_id))

    if activo:
        if activo not in descargados:
            avisos.append(("activo_no_registrado", activo))
        if presencia_modelos[activo] is False:
            avisos.append(("modelo_activo", activo))

    if fichas is not None:
        for hf_id in fichas:
            if presencia_modelos[hf_id] is False:
                avisos.append(("ficha", hf_id))

    if historial is not None:
        for hf_id in historial:
            if presencia_modelos[hf_id] is False:
                avisos.append(("historial", hf_id))

    return avisos


def modelo_descargado(hf_id):
    return hf_id in obtener_modelos_descargados()

def cambiar_modelo_activo(hf_id):
    config = cargar_config()
    config["modelos"]["activo"] = hf_id
    guardar_config(config)


def registrar_modelo_descargado(hf_id):
    config = cargar_config()

    if hf_id not in config["modelos"]["descargados"]:
        config["modelos"]["descargados"].append(hf_id)
        guardar_config(config)


def eliminar_modelo_descargado(hf_id):
    ruta_modelo = validar_ruta_modelo(hf_id)
    config = cargar_config()

    for otro_hf_id in config["modelos"]["descargados"]:
        if (otro_hf_id != hf_id and
                os.path.normcase(obtener_nombre_carpeta(otro_hf_id)) == os.path.normcase(ruta_modelo.name)):
            raise ValueError("Otro modelo registrado comparte la misma carpeta.")

    cargar_historial()
    cargar_fichas()

    if os.path.exists(ruta_modelo):
        shutil.rmtree(ruta_modelo)

    if hf_id in config["modelos"]["descargados"]:
        config["modelos"]["descargados"].remove(hf_id)

    if config["modelos"]["activo"] == hf_id:
        config["modelos"]["activo"] = ""

    guardar_config(config)
    eliminar_ficha_modelo(hf_id)
    eliminar_historial_modelo(hf_id)

