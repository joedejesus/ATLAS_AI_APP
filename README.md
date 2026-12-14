# Atlas AI

![Python](https://img.shields.io/badge/Python-3.13.2-blue)
![Torch](https://img.shields.io/badge/Torch-2.6.0%2Bcpu-red)
![Transformers](https://img.shields.io/badge/Transformers-Hugging%20Face-yellow)
![Windows](https://img.shields.io/badge/Windows-ARM64%20%7C%20AMD64-blue)
![License](https://img.shields.io/badge/License-MIT-green)

Herramienta local para descargar, gestionar y ejecutar modelos compatibles con la biblioteca Transformers de Hugging Face en Windows.

Atlas AI permite descargar, gestionar y ejecutar modelos compatibles de Hugging Face localmente, además de comparar manualmente respuestas, tiempos y resultados.

Atlas AI 1.0 está finalizado y validado en Windows ARM64 y Windows AMD64.

> 📌 Captura de Atlas AI próximamente.

---

## ¿Qué es Atlas AI?

Atlas AI es una aplicación de terminal desarrollada en Python que permite descargar, gestionar y ejecutar modelos compatibles con Transformers de Hugging Face localmente en Windows.

Su objetivo es simplificar el uso de modelos de lenguaje locales mediante una experiencia sencilla, controlada y centrada en el usuario.

---

## Capacidades actuales

- Descarga de modelos mediante HF ID.
- Descarga desde un catálogo recomendado.
- Gestión y activación de modelos descargados.
- Inferencia local mediante Transformers.
- Uso automático de plantillas de chat cuando existen.
- Configuración persistente de longitud máxima de respuesta.
- Fichas locales de modelos.
- Historial de conversaciones por modelo.
- Avisos de posibles incoherencias entre registros y carpetas.

---

## Requisitos

### Sistema operativo

- Windows ARM64 o Windows AMD64.

### Dependencias recomendadas

Antes de instalar Atlas se recomienda disponer de:

- Microsoft Visual C++ Redistributable x64.
- Microsoft Visual C++ Redistributable x86.

### Hardware recomendado

El rendimiento de Atlas depende del modelo utilizado y de los recursos disponibles en el equipo.

- Los modelos recomendados incluidos en el catálogo pueden ejecutarse en equipos con 8 GB de RAM.
- Con 16 GB de RAM la experiencia suele ser más fluida.
- Para un uso habitual y una mejor experiencia general se recomienda disponer de 32 GB de RAM.
- Atlas descarga y almacena los modelos localmente, por lo que es importante disponer de espacio libre suficiente en disco.
- Cuanto mayor sea el tamaño del modelo, mayores serán los requisitos de memoria, almacenamiento y tiempo de carga.
- Salvo que se conozcan previamente sus requisitos, no se recomienda utilizar modelos que superen aproximadamente los 10 GB.

Los requisitos reales pueden variar significativamente según el modelo seleccionado y las características del equipo.

### Conexión

Se necesita Internet para:

- Descargar modelos.
- Acceder a modelos restringidos de Hugging Face.

La inferencia se realiza localmente.

### Configuración validada

```text
Python 3.13.2
Torch 2.6.0+cpu
```

---

## Distribuciones disponibles

Actualmente existen dos distribuciones independientes.

### ARM64

Para equipos Windows ARM64.

```text
AtlasInstaller_ARM64.exe
```

### AMD64

Para equipos Windows x64 / AMD64.

```text
AtlasInstaller_AMD64.exe
```

Cada distribución debe utilizarse en su arquitectura correspondiente.

Las versiones disponibles pueden descargarse desde la sección de Releases del repositorio.

- [Releases](../../releases)

---

## Primer inicio

Durante la primera ejecución:

- Al iniciar Atlas se abre una ventana de consola y, tras unos segundos, aparece la aplicación.
- Atlas crea automáticamente sus carpetas de trabajo.
- Atlas inicializa su configuración local.
- La primera carga de un modelo puede tardar más tiempo.
- La primera inferencia suele ser más lenta que las siguientes.

Durante la carga pueden aparecer mensajes informativos de Transformers.

---

## Limitaciones actuales

- La comparación de resultados es manual.
- Atlas no evalúa automáticamente la calidad de las respuestas.
- No todos los modelos de Hugging Face son compatibles.
- El rendimiento depende del hardware disponible.
- Atlas no valida previamente los recursos necesarios para ejecutar un modelo.
- Los errores de descarga muestran información técnica, pero Atlas no identifica automáticamente la causa exacta.

---

## Desarrollo desde código fuente

En Windows, instala Python 3.13 y Git.

Clona el repositorio:

```powershell
git clone <URL_DEL_REPOSITORIO> Atlas-AI
Set-Location .\Atlas-AI
.\setup.bat
```

En un clon nuevo:

```powershell
[System.IO.File]::Copy(
    (Join-Path (Get-Location).Path 'distribucion\config.json'),
    (Join-Path (Get-Location).Path 'data\config.json'),
    $false
)

.\.venv\Scripts\python.exe .\src\main.py
```

La guía completa está disponible en:

- [Desarrollo](docs/05_DESARROLLO.md)

---

## Empaquetado y distribución

Las compilaciones generadas mediante PyInstaller quedan asociadas a la arquitectura utilizada durante la compilación.

```text
Compilación ARM64
↓
Distribución ARM64
```

```text
Compilación AMD64
↓
Distribución AMD64
```

Actualmente no existe evidencia de compatibilidad cruzada entre binarios ARM64 y AMD64 generados mediante PyInstaller.

La documentación completa se encuentra en:

- [Distribución](docs/04_DISTRIBUCION.md)
- [Preparación de releases](docs/06_RELEASES.md)

---

## Usuario final

```text
AtlasInstaller → Instalar → Abrir Atlas
```

Los modelos se descargan posteriormente desde Atlas.

---

## Modelos restringidos de Hugging Face

Algunos modelos requieren aceptar condiciones de uso y disponer de autorización previa.

Proceso resumido:

1. Solicitar acceso en Hugging Face.
2. Esperar aprobación si es requerida.
3. Autenticar el equipo mediante el cliente oficial de Hugging Face.
4. Descargar el modelo desde Atlas.

La documentación completa está disponible en:

- [Acceso a modelos restringidos](docs/07_ACCESO_MODELOS_RESTRINGIDOS.md)

---

## Contribuciones

Las propuestas, errores y consultas se gestionan mediante:

- Issues.
- Discussions.

Consulta:

- [CONTRIBUTING.md](CONTRIBUTING.md)
- los modelos pueden tener sus propias licencias y condiciones de uso.

Consulta:

- LICENSE

---

## 📚 Documentación

### Visión y planificación

- 📖 [Visión](docs/00_VISION.md)
- 🗺️ [Roadmap](docs/01_ROADMAP.md)
- ✅ [Objetivo final](docs/03_OBJETIVO_FINAL.md)

### Diseño técnico

- 🏗️ [Arquitectura](docs/02_ARQUITECTURA.md)

### Desarrollo y distribución

- 💻 [Desarrollo](docs/05_DESARROLLO.md)
- 📦 [Distribución](docs/04_DISTRIBUCION.md)
- 🚀 [Preparación de releases](docs/06_RELEASES.md)

### Modelos restringidos

- 🔐 [Acceso a modelos restringidos](docs/07_ACCESO_MODELOS_RESTRINGIDOS.md)
