# Acceso a modelos restringidos de Hugging Face

Algunos modelos de Hugging Face requieren aceptar condiciones de uso y disponer de autorización previa.

Abrir una sesión en el navegador no autentica automáticamente Atlas.

Para descargar modelos restringidos es necesario:

1. Solicitar acceso al modelo.
2. Esperar aprobación cuando sea requerida.
3. Autenticar el equipo mediante el cliente oficial de Hugging Face.
4. Descargar el modelo desde Atlas.

La autenticación suele realizarse una única vez mientras la credencial siga siendo válida.

---

## 1. Solicitar acceso

1. Crear una cuenta o iniciar sesión en Hugging Face.

2. Acceder a la página del modelo deseado.

Ejemplo:

```text
meta-llama/Llama-3.2-3B-Instruct
```

3. Leer y aceptar las condiciones de uso.

4. Solicitar acceso cuando sea necesario.

5. Esperar la aprobación si el proveedor del modelo la requiere.

---

## 2. Crear un token

Desde:

```text
Hugging Face
→ Settings
→ Access Tokens
```

Crear un token:

```text
read
```

o un token de permisos específicos que permita la lectura de repositorios restringidos.

Atlas no necesita permisos de escritura.

---

## Recomendaciones de seguridad

✅ Mantener el token privado.

✅ Guardarlo en un lugar seguro.

✅ Utilizar únicamente los permisos necesarios.

❌ No compartir el token.

❌ No incluirlo en documentación.

❌ No subirlo al repositorio.

❌ No guardarlo dentro del proyecto.

---

## 3. Autenticar el equipo

La autenticación debe realizarse desde la misma cuenta de Windows que utilizará Atlas.

---

## Si utilizas el instalador de Atlas

Atlas no incluye el cliente oficial de Hugging Face.

Si todavía no dispones de él, instala:

- Python 3.10 o superior.
- Cliente oficial de Hugging Face.

Comprobar instalación:

```powershell
python --version
```

Instalar el cliente:

```powershell
powershell -ExecutionPolicy ByPass -c "& ([scriptblock]::Create((irm https://hf.co/cli/install.ps1))) -ExcludeSkill"
```

Abrir una nueva ventana de PowerShell.

Iniciar sesión:

```powershell
hf auth login --format human
```

Comprobar la cuenta:

```powershell
hf auth whoami
```

La cuenta mostrada debe ser la misma que dispone del acceso aprobado.

---

## Si utilizas código fuente

Después de ejecutar:

```powershell
.\setup.bat
```

desde la raíz del proyecto:

```powershell
.\.venv\Scripts\hf.exe auth login --format human
```

Comprobar la cuenta:

```powershell
.\.venv\Scripts\hf.exe auth whoami
```

No es necesario instalar un cliente adicional cuando se utiliza el entorno del proyecto.

---

## 4. Descargar desde Atlas

Una vez autenticado el equipo:

1. Abrir Atlas.
2. Acceder a:

```text
Modelos → Catálogo
```

o

```text
Descargar modelo
```

3. Seleccionar el modelo o introducir su HF ID.

Atlas utilizará automáticamente las credenciales disponibles para realizar la descarga.

---

## Limitaciones

La aprobación del acceso permite descargar el modelo.

No garantiza:

- Compatibilidad con el hardware.
- Compatibilidad con la memoria disponible.
- Compatibilidad con la versión del modelo elegida.
- Rendimiento suficiente para su uso.

Cada modelo mantiene sus propios requisitos.

---

## Errores de acceso

Los errores más habituales son:

```text
401
```

o

```text
403
```

En ese caso comprobar:

- Que la solicitud fue aprobada.
- Que se utiliza la cuenta correcta.
- Que el token tiene permisos de lectura.
- Que el equipo está autenticado correctamente.
- Que existe conexión a Internet.

Después de corregir el problema se recomienda reiniciar Atlas.

---

## Verificar la autenticación

Mostrar la cuenta activa:

```powershell
hf auth whoami
```

Listar sesiones guardadas:

```powershell
hf auth list
```

Cambiar de sesión:

```powershell
hf auth switch
```

Añadir una nueva sesión:

```powershell
hf auth login --format human
```

---

## Cerrar sesión

Eliminar todas las credenciales guardadas:

```powershell
hf auth logout
```

Eliminar una credencial concreta:

```powershell
hf auth logout --token-name NOMBRE
```

Si deseas invalidar un token también en Hugging Face, elimínalo desde:

```text
Settings → Access Tokens
```

---

## Resumen

Proceso habitual:

```text
Solicitar acceso
↓
Crear token
↓
Autenticar equipo
↓
Abrir Atlas
↓
Descargar modelo
↓
Utilizar el modelo
```

La autenticación forma parte del ecosistema oficial de Hugging Face.

Atlas utiliza lasya existentes y no implementa un sistema propio de gestión de cuentas.
