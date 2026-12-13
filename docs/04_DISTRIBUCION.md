# Distribución de Atlas AI

## Distribuciones disponibles

Atlas AI dispone actualmente de dos distribuciones independientes:

### ARM64

Para equipos Windows ARM64.

```text
AtlasInstaller_ARM64.exe
```

Generada desde un entorno ARM64.

### AMD64

Para equipos Windows x64 / AMD64.

```text
AtlasInstaller_AMD64.exe
```

Generada desde un entorno AMD64.

---

## Compatibilidad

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

Pruebas realizadas:

✅ Descarga de modelos.

✅ Activación de modelos.

✅ Inferencia.

✅ Historial.

✅ Fichas.

✅ Creación automática de carpetas.

✅ Build PyInstaller.

✅ Instalador Inno Setup.

---

## Arquitectura de compilación

Las compilaciones generadas mediante PyInstaller quedan asociadas a la arquitectura utilizada para compilarlas.

Resultado validado:

```text
Compilación ARM64
↓
Binarios ARM64
↓
Windows ARM64
✅
```

```text
Compilación AMD64
↓
Binarios AMD64
↓
Windows AMD64
✅
```

Actualmente no existe evidencia de compatibilidad cruzada entre:

```text
ARM64 → AMD64
```

ni entre:

```text
AMD64 → ARM64
```

Por este motivo se recomienda:

```text
Compilar ARM64 → Distribuir ARM64

Compilar AMD64 → Distribuir AMD64
```

---

## Datos y aplicación

En ejecución empaquetada Atlas utiliza:

```text
%LOCALAPPDATA%\Atlas AI
```

Estructura:

```text
data\
  config.json
  info.json
  fichas.json
  historial.json

models\
```

Los datos del usuario permanecen separados de la aplicación.

La instalación, actualización o reinstalación no sobrescriben deliberadamente los datos existentes.

---

## Primer arranque

Durante la primera ejecución Atlas:

1. Crea las carpetas necesarias.
2. Inicializa la configuración.
3. Crea fichas e historial si no existen.
4. Prepara la estructura de trabajo.

Observaciones:

- El primer arranque puede tardar varios segundos.
- La primera carga de un modelo siempre es más lenta.
- La primera inferencia suele ser más lenta que las siguientes.

---

## Build PyInstaller

Atlas utiliza una distribución:

```text
onedir
```

La carpeta generada debe mantenerse completa.

Ejemplo:

```text
Atlas\
├─ Atlas.exe
└─ _internal\
```

Copiar únicamente:

```text
Atlas.exe
```

no es suficiente.

La carpeta completa constituye la distribución funcional.

---

## Modelos

Atlas no incluye modelos preinstalados.

Los modelos:

- Se descargan por separado.
- Requieren conexión a Internet.
- Pueden requerir autenticación.
- Pueden requerir aceptación de licencias externas.

El rendimiento depende del hardware disponible y del modelo utilizado.

---

## Dependencias recomendadas

Antes de utilizar Atlas se recomienda disponer de:

- Microsoft Visual C++ Redistributable x64.
- Microsoft Visual C++ Redistributable x86.

---

## Instalador

El instalador:

- Instala Atlas AI.
- Crea accesos directos.
- Mantiene separados los datos del usuario.
- No incluye modelos preinstalados.

No existe actualmente un sistema de actualización automática.

---

## Modelos restringidos

Atlas no incorpora un sistema propio de autenticación en Hugging Face.

El acceso a modelos restringidos requiere:

1. Solicitar acceso al modelo.
2. Obtener aprobación cuando corresponda.
3. Autenticar el equipo mediante el cliente oficial de Hugging Face.
4. Descargar el modelo desde Atlas.

Los detalles completos se describen en:

```text
07_ACCESO_MODELOS_RESTRINGIDOS.md
```

---

## Consideraciones finales

La distribución actual validada del proyecto se basa en:

```text
Python 3.13.2
Torch 2.6.0+cpu
```

y en distribuciones nativas generadas para cada arquitectura.

Actualmente la estrategia oficial es:

```text
ARM64 → ARM64

AMD64 → AMD64
```
