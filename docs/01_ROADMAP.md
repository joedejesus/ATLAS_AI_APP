# Roadmap de Atlas AI

Atlas AI 1.0 está finalizado.

Este documento refleja el estado actual del proyecto y la dirección prevista para su mantenimiento. No contiene fechas ni estimaciones.

Los criterios de aceptación se describen en 03_OBJETIVO_FINAL.md.

---

## Implementado

### Gestión de modelos

- Descarga de modelos mediante HF ID.
- Descarga de modelos desde catálogo recomendado.
- Activación y selección de modelos.
- Eliminación de modelos descargados.
- Registro automático de modelos.

### Inferencia

- Inferencia local mediante Transformers.
- Uso automático de plantillas de chat cuando existen.
- Medición de tiempos de respuesta.
- Configuración persistente de longitud máxima de respuesta.
- Comparación manual de resultados.

### Persistencia

- Configuración persistente.
- Historial de conversaciones por modelo.
- Fichas locales de modelos.
- Comprobaciones de coherencia entre registros y carpetas.

### Interfaz

- Interfaz basada en Rich.
- Menús y navegación mediante consola.
- Mensajes informativos y de advertencia.

### Distribución

- Ejecución desde código fuente.
- Build PyInstaller `onedir`.
- Instalador mediante Inno Setup.
- Distribuciones independientes para ARM64 y AMD64.

### Compatibilidad validada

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

Pruebas validadas:

- Descarga de modelos.
- Activación de modelos.
- Inferencia.
- Historial.
- Fichas.
- Creación automática de carpetas.
- Ejecución desde código fuente.
- Ejecución desde build.
- Ejecución desde instalador.

---

## Alcance de la validación

Se han validado:

✅ Código fuente ARM64.

✅ Código fuente AMD64.

✅ Build ARM64 en ARM64.

✅ Instalador ARM64 en ARM64.

✅ Build AMD64 en AMD64.

✅ Instalador AMD64 en AMD64.

Atlas funciona correctamente en ambas arquitecturas cuando se utiliza una compilación generada para la misma arquitectura de destino.

Actualmente no existe evidencia de compatibilidad cruzada entre:

```text
Build ARM64 → AMD64
```

ni entre:

```text
Build AMD64 → ARM64
```

---

## Futuro

La línea actual del proyecto es:

- Mantener la simplicidad.
- Mejorar la estabilidad.
- Mantener la compatibilidad.
- Simplificar y consolidar la documentación.
- Preservar la arquitectura actual.
- Evitar incrementos de complejidad innecesarios.

No están previstas nuevas funcionalidades de gran alcance para Atlas 1.x.
