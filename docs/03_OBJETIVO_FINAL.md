# Criterios de aceptación de Atlas 1.0

Atlas AI 1.0 está finalizado.

Este documento define los criterios que debía cumplir la versión 1.0 y su estado actual.

---

## Objetivo cumplido

Atlas permite:

- Descargar modelos compatibles de Hugging Face.
- Descargar modelos desde un catálogo recomendado.
- Activar modelos descargados.
- Ejecutar inferencia local.
- Consultar tiempos de respuesta.
- Consultar fichas de modelos.
- Consultar historial de conversaciones.
- Gestionar modelos desde una única aplicación.

---

## Ejecución

Atlas puede ejecutarse mediante:

### Código fuente

```text
Python 3.13.2
Torch 2.6.0+cpu
```

### Build PyInstaller

```text
Atlas.exe
```

### Instalador

```text
AtlasInstaller.exe
```

El usuario final no necesita preparar un entorno Python para utilizar la distribución empaquetada.

---

## Funcionalidades validadas

### Gestión de modelos

✅ Descarga mediante HF ID.

✅ Descarga desde catálogo.

✅ Activación de modelos.

✅ Eliminación de modelos.

✅ Registro de modelos.

✅ Generación de fichas.

---

### Inferencia

✅ Carga de modelos.

✅ Uso de plantillas de chat cuando existen.

✅ Generación de respuestas.

✅ Medición de tiempos.

✅ Configuración persistente de longitud máxima.

---

### Persistencia

✅ Configuración persistente.

✅ Historial de conversaciones.

✅ Fichas de modelos.

✅ Creación automática de carpetas necesarias.

✅ Conservación de datos entre sesiones.

---

### Distribución

✅ Build PyInstaller operativa.

✅ Instalador operativo.

✅ Primer arranque validado.

✅ Datos de usuario separados de la aplicación.

---

## Compatibilidad validada

Configuración validada:

```text
Python 3.13.2
Torch 2.6.0+cpu
```

Arquitecturas validadas:

```text
Windows ARM64
Windows AMD64
```

Se ha verificado correctamente:

✅ Código fuente ARM64.

✅ Código fuente AMD64.

✅ Build ARM64 en ARM64.

✅ Instalador ARM64 en ARM64.

✅ Build AMD64 en AMD64.

✅ Instalador AMD64 en AMD64.

---

## Consideraciones sobre arquitectura

Las compilaciones generadas mediante PyInstaller quedan asociadas a la arquitectura utilizada durante su generación.

Resultado validado:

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

---

## Estado

Todos los criterios definidos para Atlas AI 1.0 se consideran cumplidos.

El seguimiento de mantenimiento, compatibilidad y evolución futura se documenta en:

```text
01_ROADMAP.md
```
