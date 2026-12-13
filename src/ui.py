"""Este módulo presenta los menús, estados y resultados al usuario."""

import sys
from io import TextIOWrapper

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

if isinstance(sys.stdout, TextIOWrapper):
    sys.stdout.reconfigure(errors="backslashreplace")

console = Console()

MENSAJES_ESTADO = {
    "cargando_tokenizador": "\nCargando tokenizador...",
    "cargando_modelo": "\nCargando modelo...",
    "carga_completada": "\nTokenizador y modelo cargados correctamente.",
    "hf_id_vacio": "\nNo se ha indicado ningún HF ID.",
    "modelo_descargado": "\nEl modelo ya está descargado.",
    "ficha_ausente": "\nLa ficha no existe.",
    "regenerando_ficha": "\nRegenerando ficha...",
    "ficha_creada": "\nFicha creada correctamente.",
    "descargando_tokenizador": "\nDescargando tokenizador...",
    "descargando_modelo": "\nDescargando modelo...",
    "guardando_modelo": "\nGuardando modelo y tokenizador localmente...",
    "registrando_modelo": "\nRegistrando modelo descargado...",
    "generando_ficha": "\nGenerando ficha del modelo...",
    "descarga_completada": (
        "\nModelo descargado y registrado correctamente."
        "\nActiva el modelo desde el menú Modelos para comenzar."
    ),
}


def mostrar_estado(estado):
    print(MENSAJES_ESTADO[estado])


def mostrar_respuesta(respuesta, tiempo):
    print(f"\nAtlas: {respuesta}")
    print(f"\nTiempo: {tiempo:.2f} segundos")


def mostrar_aviso_historial():
    print("\nATENCIÓN: La respuesta se ha generado correctamente.")
    print("No se ha podido registrar esta conversación en el historial.")
    print("Esta conversación no ha sido guardada.")
    print("Revise el historial desde el menú.")
    print("Restaurar el historial elimina todas las conversaciones guardadas.")


def mostrar_error_descarga(error, archivos_eliminados=True, errores_limpieza=()):
    print("\nNo se ha podido descargar el modelo.")
    print("\nAtlas continuará funcionando con normalidad.")
    print("\nPosibles causas:")
    print("- HF ID incorrecto.")
    print("- Modelo protegido por licencia.")
    print("- Falta de acceso en Hugging Face.")
    print("- Problema de conexión a Internet.")
    print("- Espacio insuficiente en disco.")
    print("- Error durante la descarga.")
    if archivos_eliminados is None:
        print("\nNo se han eliminado archivos.")
    elif archivos_eliminados:
        print("\nLos archivos parciales han sido eliminados.")
    else:
        print("\nNo se pudieron eliminar los archivos parciales.")
    print("\nDetalles técnicos:\n")
    print(error)
    for error_limpieza in errores_limpieza:
        print(error_limpieza)


def solicitar_modelo():
    return input("\nSelecciona modelo: ")


def solicitar_mensaje():
    return input("\nTú: ")


def solicitar_hf_id():
    return input("\nHF ID: ")


def solicitar_confirmacion():
    return input("\n¿Continuar? (s/n): ")


solicitar_confirmacion_historial = solicitar_confirmacion


def solicitar_modelo_catalogo():
    return input("\nSelecciona modelo (0 para volver): ")


def solicitar_confirmacion_descarga(nombre, hf_id):
    return input(f"\n¿Descargar {nombre} ({hf_id})? (s/n): ")


def mostrar_menu_principal(version, modelo_activo):
    console.print()

    console.print(
        Panel(
            f"[bold cyan]ATLAS AI v{version}[/]\n\nModelo activo:\n{modelo_activo or 'Ninguno'}",
            border_style="cyan"
        )
    )

    if not modelo_activo:
        console.print(
            "[yellow]No hay ningún modelo activo. Entra en Modelos y después en Catálogo "
            "para descargar uno.[/]"
        )

    console.print("[green]1[/] Conversar")
    console.print("[green]2[/] Modelos")
    console.print("[green]3[/] Historial")
    console.print("[green]4[/] Información")
    console.print("[green]5[/] Configuración")
    console.print("[red]0[/] Salir")

    return input("\nOpción: ")


def mostrar_menu_configuracion(actual, opciones):
    nombre = next((nombre for nombre, valor in opciones if valor == actual), "Personalizada")
    console.print()
    console.print(Panel("[bold cyan]CONFIGURACIÓN[/]", border_style="cyan"))
    console.print("[bold cyan]Longitud máxima de respuesta[/]")
    console.print()
    console.print("Configuración actual:")
    console.print(Text(f"{nombre} ({actual})", style="bold green"))
    console.print()
    console.print("Límite de tokens generados. Valores mayores pueden requerir más tiempo y memoria.")
    console.print()
    console.print("Selecciona una opción:")
    for indice, (nombre, valor) in enumerate(opciones, start=1):
        marca = "  [bold cyan](actual)[/]" if valor == actual else ""
        console.print(f"[green]{indice}[/] {nombre} ({valor}){marca}")
    console.print()
    console.print("[red]0[/] Volver")
    return input("\nOpción: ")


def mostrar_menu_modelos(modelo_activo):
    console.print()

    console.print(
        Panel(
            f"[bold yellow]MODELOS[/]\n\nActivo:\n{modelo_activo}",
            border_style="yellow"
        )
    )

    console.print("[green]1[/] Activar modelo descargado")
    console.print("[green]2[/] Descargar modelo")
    console.print("[green]3[/] Eliminar modelo")
    console.print("[green]4[/] Catálogo")
    console.print("[green]6[/] Ver ficha")
    console.print("[red]0[/] Volver")

    return input("\nOpción: ")


def mostrar_menu_historial():
    console.print()

    console.print(
        Panel(
            "[bold magenta]HISTORIAL[/]",
            border_style="magenta"
        )
    )

    console.print("[green]1[/] Ver historial")
    console.print("[green]2[/] Restaurar historial")
    console.print("[red]0[/] Volver")

    return input("\nOpción: ")


def mostrar_error(texto, detalle=None):
    console.print(f"[bold red]{texto}[/]")
    if detalle is not None:
        console.print(Text(f"Detalle técnico: {type(detalle).__name__}: {detalle}", style="red"))


def mostrar_exito(texto):
    console.print(f"[bold green]{texto}[/]")


def mostrar_aviso(texto):
    console.print(f"[bold yellow]{texto}[/]")


def mostrar_avisos_coherencia(avisos):
    etiquetas = {
        "modelo_registrado": "Modelo registrado sin carpeta",
        "modelo_activo": "Modelo activo sin carpeta",
        "activo_no_registrado": "Modelo activo no registrado",
        "ficha": "Ficha sin carpeta de modelo",
        "historial": "Historial sin carpeta de modelo",
        "error_fichas": "No se pudieron leer las fichas",
        "error_historial": "No se pudo leer el historial",
        "error_disco": "No se pudo comprobar la carpeta",
    }
    tabla = Table(title="Avisos de coherencia")
    tabla.add_column("Aviso", style="yellow")
    tabla.add_column("Modelo o detalle")
    for tipo, detalle in avisos:
        tabla.add_row(etiquetas[tipo], Text(detalle))
    console.print(tabla)


def mostrar_catalogo(catalogo):
    tabla = Table(title="Catálogo")

    tabla.add_column("#", style="cyan")
    tabla.add_column("Nombre", style="green")
    tabla.add_column("HF ID", style="yellow")

    for indice, (nombre, hf_id) in enumerate(catalogo.items(), start=1):
        tabla.add_row(str(indice), nombre, hf_id)

    console.print(tabla)


def mostrar_modelos(modelos):
    tabla = Table(title="Modelos")

    tabla.add_column("#", style="cyan")
    tabla.add_column("Modelo", style="green")

    for indice, modelo in enumerate(modelos, start=1):
        tabla.add_row(str(indice), modelo)

    console.print(tabla)


def mostrar_ficha(ficha):
    tabla = Table(title="Ficha del modelo")
    tabla.add_column("Campo", style="cyan")
    tabla.add_column("Valor", style="green")

    for campo, valor in ficha.items():
        tabla.add_row(Text(str(campo)), Text(str(valor)))

    console.print(tabla)


def mostrar_historial(modelo, conversaciones):
    console.print(Text(f"Historial: {modelo}", style="bold magenta"))

    for indice, conversacion in enumerate(conversaciones, start=1):
        contenido = Text()
        contenido.append("Fecha: ", style="bold cyan")
        contenido.append(f"{conversacion['fecha']}\n")
        contenido.append("Pregunta:\n", style="bold cyan")
        contenido.append(f"{conversacion['pregunta']}\n")
        contenido.append("Respuesta:\n", style="bold cyan")
        contenido.append(f"{conversacion['respuesta']}\n")
        contenido.append("Tiempo: ", style="bold cyan")
        contenido.append(f"{conversacion['tiempo']} segundos\n")
        contenido.append("Longitud máxima de respuesta: ", style="bold cyan")
        contenido.append(str(conversacion.get("max_new_tokens", "No registrado")))
        console.print(Panel(contenido, title=f"Conversación {indice}", border_style="magenta"))


def mostrar_informacion(info):
    console.print()

    console.print(
        Panel(
            "[bold cyan]INFORMACIÓN[/]",
            border_style="cyan"
        )
    )

    console.print(f"[green]Versión:[/] {info['version']}")

    console.print()

    console.print(info["descripcion"])

    console.print()

    console.print("[yellow]GUÍA[/]")

    for paso in info["guia"]:
        console.print(f"• {paso}")

    console.print()

    console.print("[yellow]FLUJO[/]")
    console.print(" -> ".join(info["flujo"]))

    console.print()

    console.print(info["nota"])

    input("\nPulsa ENTER para volver...")

