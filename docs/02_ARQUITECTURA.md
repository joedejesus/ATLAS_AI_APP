# Arquitectura de Atlas AI

## Módulos y responsabilidades

| Archivo | Responsabilidad |
|----------|----------|
| `inicializar_atlas.py` | Preparar la estructura de trabajo y seleccionar rutas. |
| `src/main.py` | Coordinar el arranque, los menús y las acciones del usuario. |
| `src/config.py` | Gestionar configuración, fichas, rutas y comprobaciones de coherencia. |
| `src/historial.py` | Gestionar almacenamiento y consulta del historial. |
| `src/ai_engine.py` | Cargar modelos y generar respuestas. |
| `src/descargar_modelo.py` | Descargar, registrar y almacenar modelos. |
| `src/ui.py` | Mostrar menús, tablas, mensajes y resultados. |
| `Atlas.spec` | Definir el empaquetado mediante PyInstaller. |
| `setup.bat` | Preparar el entorno de desarrollo. |

---

## Persistencia

### Configuración

```text
data/config.json
```

Contiene:

- Configuración general.
- Catálogo de modelos.
- Registro de modelos descargados.
- Modelo activo.
- Configuración de inferencia.

---

### Fichas

```text
data/fichas.json
```

Contiene información descriptiva de los modelos descargados.

---

### Historial

```text
data/historial.json
```

Contiene las conversaciones guardadas por modelo.

El historial no se utiliza como memoria conversacional.

---

### Información

```text
data/info.json
```

Contiene la información mostrada al usuario desde Atlas.

---

### Modelos

```text
models/
```

Contiene los modelos descargados localmente.

---

## Integridad de datos

Al iniciarse, Atlas comprueba la coherencia entre:

- Registros de configuración.
- Fichas.
- Historial.
- Carpetas de modelos.

Si detecta inconsistencias, muestra avisos informativos.

Atlas no repara automáticamente los datos ni modifica registros sin confirmación del usuario.

---

## Escritura de datos

La escritura de:

- Configuración.
- Fichas.
- Historial.

se realiza mediante archivos temporales y sustitución controlada.

Las operaciones que afectan simultáneamente a varios archivos no constituyen una transacción única.

Una interrupción inesperada puede dejar estados parcialmente actualizados.

Se recomienda conservar copias de seguridad de los datos importantes.

---

## Flujos principales

### Arranque

Atlas:

1. Determina la raíz de trabajo.
2. Comprueba la estructura necesaria.
3. Crea carpetas ausentes cuando procede.
4. Comprueba la coherencia de los datos.
5. Abre el menú principal.

En ejecución empaquetada:

```text
%LOCALAPPDATA%\Atlas AI
```

se utiliza como directorio de trabajo del usuario.

En código fuente:

```text
data/
models/
```

permanecen dentro del proyecto.

---

### Descarga de modelos

El usuario:

- Introduce un HF ID.
- O selecciona una recomendación del catálogo.

Atlas:

1. Valida el destino.
2. Descarga modelo y tokenizador.
3. Registra el modelo.
4. Genera la ficha local.
5. Actualiza la configuración.

Si ocurre un error, Atlas intenta restaurar los datos creados parcialmente e informa del resultado.

---

### Inferencia

Atlas:

1. Carga el modelo activo.
2. Carga el tokenizador asociado.
3. Utiliza la plantilla de chat si existe.
4. Genera la respuesta.
5. Mide el tiempo de ejecución.
6. Guarda la conversación en el historial.

La longitud máxima de respuesta es configurable y persistente.

Los modelos conservan su comportamiento original; Atlas no añade instrucciones propias.

La comparación entre modelos se realiza manualmente por parte del usuario.

---

### Eliminación

Eliminar un modelo implica:

- Eliminar el modelo descargado.
- Eliminar su ficha.
- Eliminar su historial.

La operación requiere confirmación previa.

Si Atlas no puede leer correctamente las fichas o el historial, cancela la operación antes de modificar los datos.

---

## Decisiones técnicas

### Inferencia

Atlas utiliza:

```text
AutoTokenizer
AutoModelForCausalLM
```

No se garantiza compatibilidad con todos los modelos publicados en Hugging Face.

---

### Plantillas de chat

Cuando existen, Atlas utiliza las plantillas proporcionadas por el propio modelo.

Atlas no añade instrucciones de sistema adicionales.

---

### Codificación

Atlas respeta la codificación disponible en la consola del sistema.

Los caracteres no soportados se representan mediante secuencias Unicode sin modificar los datos almacenados.

---

### Hardware

Atlas no realiza comprobaciones previas de hardware.

La carga, ejecución y rendimiento dependen de:

- CPU.
- Memoria disponible.
- Tamaño del modelo.
- Dependencias utilizadas por el modelo.

---

### Distribución

La arquitectura de la compilación se documenta en:

```text
04_DISTRIBUCION.md
06_RELEASES.md
```

La arquitectura de la build generada depende de la arquitectura utilizada durante la compilación.
