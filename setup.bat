@echo off
REM ====================================================================
REM Script de Automatización de Entorno de Desarrollo Python GUI
REM Autor: Nayib de la Cruz Márquez
REM ====================================================================
echo [STATUS] Iniciando construccion del taller digital...

:: 1. Crear entorno virtual si no existe
if not exist venv_gui (
    echo [STATUS] Creando entorno virtual aislado venv_gui...
    python -m venv venv_gui
) else (
    echo [STATUS] El entorno virtual venv_gui ya se encuentra inicializado.
)

:: 2. Activar entorno virtual e instalar requerimientos
echo [STATUS] Activando entorno e inyectando dependencias...
call venv_gui\Scripts\activate.bat

echo [STATUS] Actualizando pip...
python -m pip install --upgrade pip

echo [STATUS] Instalando dependencias del archivo requirements.txt...
pip install -r requirements.txt

echo ====================================================================
echo [EXITO] Entorno virtual configurado de manera quirurgica.
echo [INFO] Para iniciar la validacion ejecuta: python src/main_gui.py
echo ====================================================================
pause