# Preparación de releases

Guía para generar, validar y distribuir versiones de Atlas AI.

Configuración de referencia:

```text
Python 3.13.2
Torch 2.6.0+cpu
```

Arquitecturas validadas:

```text
Windows ARM64
Windows AMD64
```

---

## Flujo general

```text
Código fuente
↓
setup.bat
↓
Atlas desde Python
↓
PyInstaller
↓
Build nativa
↓
Inno Setup
↓
Instalador
↓
Usuario final
```

Importante:

```text
Compilación ARM64
↓
Build ARM64
↓
Instalador ARM64
```

```text
Compilación AMD64
↓
Build AMD64
↓
Instalador AMD64
```

La arquitectura de la compilación determina la arquitectura de la distribución generada.

---

## 1. Preparar el código

Antes de generar una release:

- Revisar el código fuente.
- Revisar la documentación.
- Revisar la licencia.
- Revisar las plantillas de distribución.
- Revisar los cambios pendientes.

Si se utiliza Git:

```powershell
git status --short --untracked-files=all
git --no-pager diff --cached --name-only
```

No distribuir:

- Datos personales.
- Historiales de usuario.
- Modelos descargados.
- Entornos virtuales.
- Tokens o credenciales.

---

## 2. Preparar el entorno

Desde la raíz del proyecto:

```powershell
.\setup.bat
```

Comprobar:

```powershell
.\.venv\Scripts\python.exe -m pip check
```

La release debe construirse sobre un entorno funcional y validado.

---

## 3. Generar la build

Comando:

```powershell
.\.venv\Scripts\python.exe -m PyInstaller --noconfirm .\Atlas.spec
```

Resultado esperado:

```text
dist\Atlas\
├─ Atlas.exe
└─ _internal\
```

Importante:

- No distribuir únicamente `Atlas.exe`.
- La carpeta completa constituye la build funcional.
- `build\Atlas` contiene archivos temporales de compilación.

---

## 4. Validar la build

Comprobar:

✅ Arranque.

✅ Configuración.

✅ Descarga de modelos.

✅ Activación de modelos.

✅ Inferencia.

✅ Fichas.

✅ Historial.

✅ Persistencia de datos.

✅ Creación automática de carpetas.

✅ Longitudes de respuesta configurables.

Modelos mínimos recomendados para validación:

```text
TinyLlama
SmolLM
```

---

## 5. Generar el instalador

Instalar:

```text
Inno Setup 7
```

Revisar:

```text
distribucion\Atlas.iss
```

Compilar:

```powershell
"C:\Program Files\Inno Setup 7\ISCC.exe" ".\distribucion\Atlas.iss"
```

Resultado esperado:

```text
AtlasInstaller.exe
```

---

## 6. Renombrar artefactos

### Release ARM64

```text
dist_ARM64
├─ Atlas_ARM64
└─ AtlasInstaller_ARM64.exe
```

### Release AMD64

```text
dist_AMD64
├─ Atlas_AMD64
└─ AtlasInstaller_AMD64.exe
```

Se recomienda conservar ambas distribuciones por separado.

---

## 7. Validar el instalador

Comprobar:

✅ Instalación.

✅ Arranque.

✅ Creación de carpetas.

✅ Descarga de modelos.

✅ Inferencia.

✅ Historial.

✅ Desinstalación.

✅ Conservación de datos de usuario.

---

## 8. Requisitos para el usuario final

Antes de instalar Atlas se recomienda disponer de:

```text
Microsoft Visual C++ Redistributable x64
Microsoft Visual C++ Redistributable x86
```

Atlas no incluye modelos preinstalados.

La descarga de modelos requiere conexión a Internet.

---

## 9. Publicación

Publicar únicamente artefactos validados.

Incluir:

- Notas de versión.
- Arquitectura de destino.
- Requisitos.
- Limitaciones conocidas.

Documentar la arquitectura correspondiente:

```text
AtlasInstaller_ARM64.exe
→ Windows ARM64
```

```text
AtlasInstaller_AMD64.exe
→ Windows AMD64
```

No asumir compatibilidad cruzada entre arquitecturas.

---

## Estado actual

Configuración validada:

```text
Python 3.13.2
Torch 2.6.0+cpu
```

Resultado validado:

```text
ARM64
↓
Compilar ARM64
↓
Distribuir ARM64
✅
```

```text
AMD64
↓
Compilar AMD64
↓
Distribuir AMD64
✅
```

Actualmente no existe evidencia de compatibilidad cruzada ARM64 ↔ AMD64 en binarios generados mediante PyInstaller.