"""Este script prepara el directorio de trabajo y la estructura de datos."""

import os
import sys
from pathlib import Path


def preparar_directorio():
    if getattr(sys, "frozen", False):
        local_appdata = os.environ.get("LOCALAPPDATA")
        if not local_appdata:
            raise RuntimeError("No se ha definido LOCALAPPDATA.")
        raiz = Path(local_appdata) / "Atlas AI"
        raiz.mkdir(exist_ok=True)
    else:
        raiz = Path(__file__).resolve().parent
    os.chdir(raiz)


def inicializar_estructura():
    directorio_datos = Path("data")
    if getattr(sys, "frozen", False):
        config = directorio_datos / "config.json"
        if not config.exists():
            otros_datos = any(
                ruta.name not in ("data", "models") for ruta in Path(".").iterdir()
            )
            datos_existentes = directorio_datos.exists() and any(
                ruta.name != "info.json" for ruta in directorio_datos.iterdir()
            )
            modelos = Path("models")
            modelos_existentes = modelos.exists() and any(modelos.iterdir())
            if otros_datos or datos_existentes or modelos_existentes:
                raise RuntimeError(
                    "Se han encontrado datos de Atlas, pero falta la configuración necesaria "
                    "para cargarlos correctamente. Recupera o revisa la configuración anterior."
                )

        directorio_datos.mkdir(exist_ok=True)
        plantillas = Path(sys._MEIPASS) / "plantillas"
        for nombre in ("config.json", "info.json"):
            destino = directorio_datos / nombre
            if not destino.exists():
                contenido = (plantillas / nombre).read_bytes()
                try:
                    with destino.open("xb") as archivo:
                        archivo.write(contenido)
                except FileExistsError:
                    if not destino.is_file():
                        raise

    directorio_datos.mkdir(exist_ok=True)
    Path("models").mkdir(exist_ok=True)

    for nombre in ("fichas.json", "historial.json"):
        archivo = directorio_datos / nombre
        try:
            with archivo.open("x", encoding="utf-8") as archivo_json:
                archivo_json.write("{}")
        except FileExistsError:
            if not archivo.is_file():
                raise

    for nombre in ("config.json", "info.json"):
        archivo = directorio_datos / nombre
        if not archivo.is_file():
            raise FileNotFoundError(f"Archivo obligatorio no encontrado: {archivo}")

