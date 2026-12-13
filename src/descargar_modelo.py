"""Este módulo descarga, guarda y registra modelos locales."""

import shutil
import stat

from transformers import AutoTokenizer, AutoModelForCausalLM

from config import (
    validar_ruta_modelo,
    modelo_descargado,
    registrar_modelo_descargado,
    crear_ficha_modelo,
    obtener_ficha_modelo,
    cargar_fichas,
    guardar_fichas,
)
from ui import mostrar_estado, mostrar_error_descarga

def descargar_modelo(hf_id):
    if hf_id == "":
        mostrar_estado("hf_id_vacio")
        return

    try:
        ficha = obtener_ficha_modelo(hf_id)
    except (OSError, ValueError) as error:
        mostrar_error_descarga(error, None)
        return

    if modelo_descargado(hf_id):
        if ficha is None:
            mostrar_estado("modelo_descargado")
            mostrar_estado("ficha_ausente")
            mostrar_estado("regenerando_ficha")
            try:
                crear_ficha_modelo(hf_id)
            except (OSError, ValueError) as error:
                mostrar_error_descarga(error, None)
                return
            mostrar_estado("ficha_creada")
        else:
            mostrar_estado("modelo_descargado")

        return

    ficha_creada = False
    carpeta_creada = False
    identidad_carpeta = None

    try:
        ruta_modelo = validar_ruta_modelo(hf_id)
        ruta_modelo.parent.mkdir(exist_ok=True)
        ruta_modelo = validar_ruta_modelo(hf_id)
        ruta_modelo.mkdir()
        carpeta_creada = True
        estado_carpeta = ruta_modelo.stat(follow_symlinks=False)
        if not estado_carpeta.st_ino:
            raise OSError("No se pudo verificar la identidad de la carpeta del modelo.")
        identidad_carpeta = (estado_carpeta.st_dev, estado_carpeta.st_ino)

        mostrar_estado("descargando_tokenizador")
        tokenizador = AutoTokenizer.from_pretrained(hf_id)

        mostrar_estado("descargando_modelo")
        modelo = AutoModelForCausalLM.from_pretrained(hf_id)

        mostrar_estado("guardando_modelo")
        tokenizador.save_pretrained(str(ruta_modelo))
        modelo.save_pretrained(str(ruta_modelo))

        mostrar_estado("registrando_modelo")
        mostrar_estado("generando_ficha")
        fichas_anteriores = cargar_fichas()
        crear_ficha_modelo(hf_id)
        ficha_creada = True
        registrar_modelo_descargado(hf_id)

    except Exception as error:
        errores_limpieza = []
        if ficha_creada:
            try:
                guardar_fichas(fichas_anteriores)
            except Exception as error_fichas:
                errores_limpieza.append(f"No se pudo restaurar la ficha: {error_fichas}")

        archivos_eliminados = None
        if carpeta_creada:
            try:
                try:
                    estado_carpeta = ruta_modelo.stat(follow_symlinks=False)
                except FileNotFoundError:
                    estado_carpeta = None
                if estado_carpeta is not None:
                    if (identidad_carpeta is None or not stat.S_ISDIR(estado_carpeta.st_mode)
                            or (estado_carpeta.st_dev, estado_carpeta.st_ino) != identidad_carpeta
                            or ruta_modelo.resolve(strict=True) != ruta_modelo):
                        raise OSError("La carpeta del modelo ha cambiado; se conserva sin eliminar.")
                    shutil.rmtree(ruta_modelo)
                archivos_eliminados = True
            except OSError as error_archivos:
                archivos_eliminados = False
                errores_limpieza.append(f"No se pudieron eliminar los archivos: {error_archivos}")

        mostrar_error_descarga(error, archivos_eliminados, errores_limpieza)
        return

    mostrar_estado("descarga_completada")

    