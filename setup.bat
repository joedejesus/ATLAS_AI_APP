@rem Atlas AI: prepara y verifica el entorno de desarrollo.
@echo off
setlocal

echo ==========================
echo      ATLAS AI SETUP
echo ==========================
echo.

pushd "%~dp0"
if errorlevel 1 goto error_directorio

if not exist "requirements.txt" goto error_requirements

echo Comprobando Python...
python --version
if errorlevel 1 goto error_python

echo.
echo Creando entorno virtual...
python -m venv ".venv"
if errorlevel 1 goto error_venv
if not exist ".venv\Scripts\python.exe" goto error_venv
if not exist ".venv\Scripts\activate.bat" goto error_venv

echo.
echo Activando entorno virtual...
set "VIRTUAL_ENV="
call ".venv\Scripts\activate.bat"
if errorlevel 1 goto error_activacion
if /I not "%VIRTUAL_ENV%"=="%CD%\.venv" goto error_activacion

echo.
echo Comprobando pip...
".venv\Scripts\python.exe" -I -m pip --version
if errorlevel 1 goto error_pip

echo.
echo Actualizando pip...
".venv\Scripts\python.exe" -I -m pip install --upgrade pip
if errorlevel 1 goto error_actualizacion

echo.
echo Instalando dependencias...
".venv\Scripts\python.exe" -I -m pip install -r "requirements.txt"
if errorlevel 1 goto error_instalacion

echo.
echo Verificando dependencias...
".venv\Scripts\python.exe" -I -m pip check
if errorlevel 1 goto error_verificacion

for /f "usebackq eol=# tokens=1,2 delims==" %%A in ("requirements.txt") do (
    if "%%B"=="" goto error_verificacion
    ".venv\Scripts\python.exe" -I -c "import sys; from importlib.metadata import version; sys.exit(version(sys.argv[1]) != sys.argv[2])" "%%A" "%%B"
    if errorlevel 1 goto error_verificacion
)

echo.
echo ==========================
echo Instalacion completada
echo ==========================
echo.
popd
pause
exit /b 0

:error_directorio
set "PASO=No se pudo acceder al directorio de Atlas."
goto fallo_sin_directorio

:error_requirements
set "PASO=No se encontro requirements.txt."
goto fallo

:error_python
set "PASO=Python no esta instalado o no esta disponible en PATH."
goto fallo

:error_venv
set "PASO=No se pudo crear el entorno virtual .venv."
goto fallo

:error_activacion
set "PASO=No se pudo activar el entorno virtual .venv."
goto fallo

:error_pip
set "PASO=pip no funciona en el entorno virtual."
goto fallo

:error_actualizacion
set "PASO=No se pudo actualizar pip."
goto fallo

:error_instalacion
set "PASO=No se pudieron instalar las dependencias de requirements.txt."
goto fallo

:error_verificacion
set "PASO=La verificacion de dependencias ha fallado."
goto fallo

:fallo
popd
:fallo_sin_directorio
echo.
echo ==========================
echo Instalacion fallida
echo %PASO%
echo ==========================
echo.
pause
exit /b 1
