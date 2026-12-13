# Desarrollo de Atlas AI

## Estructura del proyecto

```text
ATLAS_AI_APP\
│
├─ src\                  módulos de la aplicación
├─ data\                 configuración e información en desarrollo
├─ models\               modelos descargados en desarrollo
├─ distribucion\         plantillas y scripts de distribución
├─ docs\                 documentación
│
├─ inicializar_atlas.py
├─ setup.bat
├─ requirements.txt
├─ Atlas.spec
├─ README.md
│
├─ dist_ARM64\           artefactos ARM64 validados
└─ dist_AMD64\           artefactos AMD64 validados
```

Las responsabilidades de cada módulo se describen en:

```text
02_ARQUITECTURA.md
```

---

## Entorno de referencia

Configuración validada:

```text
Python 3.13.2
Torch 2.6.0+cpu
```

Sistema operativo validado:

```text
Windows ARM64
Windows AMD64
```

VS Code es opcional.

---

## Preparación

Obtén el código fuente y abre una terminal en la raíz del proyecto.

Requisitos:

- Python disponible en PATH.
- Conexión a Internet.
- Espacio suficiente para dependencias y modelos.

Preparar el entorno:

```powershell
.\setup.bat
```

El script:

- Crea `.venv`.
- Actualiza pip cuando es necesario.
- Instala las dependencias del proyecto.
- Verifica la instalación.

No:

- Descarga modelos.
- Inicia Atlas.
- Instala PyInstaller.

La preparación de builds se documenta en:

```text
06_RELEASES.md
```

---

## Configuración inicial

En un clon nuevo:

```powershell
[System.IO.File]::Copy(
    (Join-Path (Get-Location).Path 'distribucion\config.json'),
    (Join-Path (Get-Location).Path 'data\config.json'),
    $false
)
```

El comando no sobrescribe una configuración existente.

`data\info.json` forma parte del proyecto y no necesita copiarse.

Si existen modelos o datos previos y falta `data\config.json`, recupera la configuración anterior en lugar de crear una nueva.

---

## Ejecución

Desde la raíz del proyecto:

```powershell
.\.venv\Scripts\python.exe .\src\main.py
```

---

## Uso con VS Code

1. Abrir la carpeta del proyecto.
2. Instalar la extensión oficial de Python.
3. Seleccionar:

```text
.venv\Scripts\python.exe
```

mediante:

```text
Python: Select Interpreter
```

4. Ejecutar Atlas desde la terminal integrada.

---

## Diferencias entre código fuente y distribución

### Código fuente

Utiliza:

```text
data\
models\
```

dentro de la raíz del proyecto.

### Distribución empaquetada

Utiliza:

```text
%LOCALAPPDATA%\Atlas AI
```

Los datos no se migran automáticamente entre ambos modos de ejecución.

---

## Compilación

Atlas puede compilarse desde:

```text
Windows ARM64
```

o

```text
Windows AMD64
```

Importante:

Las compilaciones generadas mediante PyInstaller quedan asociadas a la arquitectura utilizada durante la compilación.

```text
Compilación ARM64
↓
Build ARM64
```

```text
Compilación AMD64
↓
Build AMD64
```

La distribución cruzada entre arquitecturas no forma parte de la configuración validada actualmente.

Toda la información relacionada con builds y releases se encuentra en:

```text
04_DISTRIBUCION.md
06_RELEASES.md
```

---

## Acceso a modelos restringidos

Atlas utiliza las credenciales configuradas mediante el cliente oficial de Hugging Face.

La preparación de credenciales y permisos se documenta en:

```text
07_ACCESO_MODELOS_RESTRINGIDOS.md
```

No es necesario modificar el código para utilizar modelos restringidos.

---

## Datos durante el desarrollo

Antes de compartir o publicar el proyecto:

- Revisar el contenido de `data`.
- Revisar el contenido de `models`.
- No publicar conversaciones personales.
- No publicar configuraciones privadas.
- No publicar modelos descargados.
- No publicar entornos virtuales.
- No publicar credenciales.

`.gitignore` ayuda a excluir archivos locales, pero no sustituye una revisión manual antes de publicar.

Se recomienda revisar expresamente todo el contenido que vaya a distribuirse o subirse al repositorio.
