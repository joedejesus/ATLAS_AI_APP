"""Este módulo inicializa la aplicación y coordina sus menús."""

import sys
from pathlib import Path

sys.path.insert(1, str(Path(__file__).resolve().parent.parent))

from inicializar_atlas import inicializar_estructura, preparar_directorio
from ai_engine import MotorAtlasAI
from descargar_modelo import descargar_modelo

from config import (
    LONGITUDES_RESPUESTA,
    comprobar_coherencia,
    obtener_max_new_tokens,
    cambiar_max_new_tokens,
    obtener_modelo_activo,
    obtener_modelos_descargados,
    obtener_modelos_recomendados,
    obtener_ficha_modelo,
    obtener_informacion,
    cambiar_modelo_activo,
    eliminar_modelo_descargado,
    modelo_descargado
)

from historial import cargar_historial, restaurar_historial

from ui import (
    mostrar_menu_principal,
    mostrar_menu_modelos,
    mostrar_menu_historial,
    mostrar_menu_configuracion,
    mostrar_catalogo,
    mostrar_informacion,
    mostrar_modelos,
    mostrar_ficha,
    mostrar_historial,
    mostrar_respuesta,
    solicitar_modelo,
    solicitar_mensaje,
    solicitar_hf_id,
    solicitar_confirmacion,
    solicitar_modelo_catalogo,
    solicitar_confirmacion_descarga,
    mostrar_error,
    mostrar_exito,
    mostrar_aviso,
    mostrar_avisos_coherencia
)


def seleccionar_modelo(modelos):
    mostrar_modelos(modelos)
    opcion = solicitar_modelo()

    if opcion.isdecimal():
        try:
            indice = int(opcion)
        except ValueError:
            mostrar_error("Opción no válida.")
            return None

        if indice == 0:
            return None

        if 1 <= indice <= len(modelos):
            return modelos[indice - 1]

    mostrar_error("Opción no válida.")
    return None


def conversar():
    if not modelo_descargado(obtener_modelo_activo()):
        mostrar_error("El modelo activo no está descargado.")
        return

    try:
        motor = MotorAtlasAI()
    except Exception as error:
        mostrar_error("No se pudo cargar el modelo activo.", error)
        return

    mostrar_aviso("Escribe 'volver' para salir. Cada pregunta se procesa de forma independiente.")

    while True:
        mensaje = solicitar_mensaje()

        if mensaje.lower() == "volver":
            break

        try:
            respuesta, tiempo = motor.generar_respuesta(mensaje)
        except Exception as error:
            mostrar_error("No se pudo generar la respuesta.", error)
            return
        mostrar_respuesta(respuesta, tiempo)


def descargar_modelo_manual():
    hf_id = solicitar_hf_id().strip()

    if hf_id == "":
        mostrar_error("No se ha indicado ningún HF ID.")
        return

    descargar_modelo(hf_id)


def descargar_modelo_recomendado(catalogo):
    mostrar_catalogo(catalogo)

    if not catalogo:
        mostrar_error("No hay modelos recomendados.")
        return

    opcion = solicitar_modelo_catalogo().strip()
    try:
        indice = int(opcion)
    except ValueError:
        mostrar_error("Opción no válida.")
        return

    if indice == 0:
        return

    modelos = list(catalogo.items())
    if not 1 <= indice <= len(modelos):
        mostrar_error("Opción no válida.")
        return

    nombre, hf_id = modelos[indice - 1]
    confirmacion = solicitar_confirmacion_descarga(nombre, hf_id).strip().lower()
    if confirmacion == "s":
        descargar_modelo(hf_id)
    elif confirmacion != "n":
        mostrar_error("Opción no válida.")


def menu_modelos():
    while True:
        opcion = mostrar_menu_modelos(obtener_modelo_activo())

        match opcion:
            case "1":
                modelos = obtener_modelos_descargados()

                if not modelos:
                    mostrar_error("No hay modelos descargados.")
                    continue

                modelo = seleccionar_modelo(modelos)

                if modelo:
                    try:
                        cambiar_modelo_activo(modelo)
                    except (OSError, ValueError) as error:
                        mostrar_error("No se pudo activar el modelo.", error)
                    else:
                        mostrar_exito("Modelo activado.")

            case "2":
                descargar_modelo_manual()

            case "3":
                modelos = obtener_modelos_descargados()

                if not modelos:
                    mostrar_error("No hay modelos descargados.")
                    continue

                modelo = seleccionar_modelo(modelos)

                if modelo:
                    if modelo == obtener_modelo_activo():
                        mostrar_error("No se puede eliminar el modelo activo.")
                    else:
                        mostrar_aviso(
                            "Se eliminarán el modelo seleccionado, su ficha y su historial asociado."
                        )
                        confirmacion = solicitar_confirmacion().strip().lower()
                        if confirmacion == "s":
                            try:
                                eliminar_modelo_descargado(modelo)
                            except (OSError, ValueError) as error:
                                mostrar_error(
                                    "No se pudo eliminar el modelo. Algunos cambios podrían haberse "
                                    "aplicado; revisa los datos.",
                                    error,
                                )
                            else:
                                mostrar_exito("Modelo eliminado.")
                        elif confirmacion != "n":
                            mostrar_error("Opción no válida.")

            case "4":
                catalogo = obtener_modelos_recomendados()
                descargar_modelo_recomendado(catalogo)

            case "6":
                modelos = obtener_modelos_descargados()

                if not modelos:
                    mostrar_error("No hay modelos descargados.")
                    continue

                mostrar_aviso("Selecciona 0 para volver.")
                modelo = seleccionar_modelo(modelos)

                if modelo:
                    try:
                        ficha = obtener_ficha_modelo(modelo)
                    except (OSError, ValueError) as error:
                        mostrar_error(
                            "No se pudo leer la ficha. Revisa o recupera el archivo de fichas.",
                            error,
                        )
                        continue
                    if ficha is None:
                        mostrar_aviso("No existe ficha para este modelo.")
                    else:
                        mostrar_ficha(ficha)

            case "0":
                break

            case _:
                mostrar_error("Opción no válida.")


def menu_historial():
    mensaje_error = (
        "No se pudo leer o mostrar el historial. Puedes recuperar una copia de "
        "seguridad; restaurarlo elimina todas las conversaciones guardadas."
    )
    while True:
        opcion = mostrar_menu_historial()

        match opcion:
            case "1":
                try:
                    registros = cargar_historial()
                except (OSError, ValueError) as error:
                    mostrar_error(mensaje_error, error)
                    continue

                if not any(registros.values()):
                    mostrar_aviso("No hay conversaciones guardadas.")
                    continue

                modelos = list(dict.fromkeys([
                    *obtener_modelos_descargados(),
                    *registros,
                ]))
                mostrar_aviso("Selecciona 0 para volver.")
                modelo = seleccionar_modelo(modelos)

                if modelo:
                    conversaciones = registros.get(modelo, [])
                    if not conversaciones:
                        mostrar_aviso("Este modelo no tiene conversaciones guardadas.")
                    elif any(
                        not {"fecha", "pregunta", "respuesta", "tiempo"} <= conversacion.keys()
                        for conversacion in conversaciones
                    ):
                        mostrar_error(
                            mensaje_error,
                            ValueError("Hay conversaciones con campos incompletos."),
                        )
                    else:
                        mostrar_historial(modelo, conversaciones)

            case "2":
                mostrar_aviso("Se eliminarán todas las conversaciones guardadas.")
                confirmar = solicitar_confirmacion()

                if confirmar.lower() == "s":
                    try:
                        restaurar_historial()
                    except OSError as error:
                        mostrar_error("No se pudo restaurar el historial.", error)
                    else:
                        mostrar_exito("Historial restaurado.")

            case "0":
                break

            case _:
                mostrar_error("Opción no válida.")


def menu_informacion():
    info = obtener_informacion()
    mostrar_informacion(info)


def menu_configuracion():
    while True:
        try:
            actual = obtener_max_new_tokens()
        except (OSError, ValueError, KeyError) as error:
            mostrar_error("No se pudo leer la configuración.", error)
            return

        opcion = mostrar_menu_configuracion(actual, LONGITUDES_RESPUESTA).strip()
        if opcion == "0":
            return
        valores = {str(indice): valor for indice, (_, valor) in enumerate(LONGITUDES_RESPUESTA, 1)}
        if opcion not in valores:
            mostrar_error("Opción no válida.")
            continue
        try:
            cambiar_max_new_tokens(valores[opcion])
        except (OSError, ValueError, KeyError) as error:
            mostrar_error("No se pudo guardar la configuración.", error)
        else:
            mostrar_exito("Longitud máxima de respuesta actualizada.")


def main():
    try:
        preparar_directorio()
        inicializar_estructura()
    except (OSError, RuntimeError) as error:
        raise SystemExit(f"No se pudo iniciar Atlas: {error}") from error

    try:
        avisos = comprobar_coherencia()
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise SystemExit(
            "No se pudo leer la configuración. Revisa o recupera data/config.json "
            f"sin reemplazar los datos existentes. Detalle: {error}"
        ) from error
    if avisos:
        mostrar_avisos_coherencia(avisos)

    while True:
        info = obtener_informacion()
        opcion = mostrar_menu_principal(info["version"], obtener_modelo_activo())

        match opcion:
            case "1":
                conversar()

            case "2":
                menu_modelos()

            case "3":
                menu_historial()

            case "4":
                menu_informacion()

            case "5":
                menu_configuracion()

            case "0":
                break

            case _:
                mostrar_error("Opción no válida.")


if __name__ == "__main__":
    main()

