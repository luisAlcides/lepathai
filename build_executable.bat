@echo off
echo ========================================
echo    Roadmap Matematicas DS IA - Builder
echo ========================================
echo.

echo [1/5] Verificando Python...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python no esta instalado o no esta en el PATH
    echo Por favor instala Python 3.8+ desde https://python.org
    pause
    exit /b 1
)

echo.
echo [2/5] Instalando dependencias...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: No se pudieron instalar las dependencias
    pause
    exit /b 1
)

echo.
echo [3/5] Instalando PyInstaller...
pip install pyinstaller
if %errorlevel% neq 0 (
    echo ERROR: No se pudo instalar PyInstaller
    pause
    exit /b 1
)

echo.
echo [4/5] Creando ejecutable...
pyinstaller roadmap_app.spec --clean
if %errorlevel% neq 0 (
    echo ERROR: No se pudo crear el ejecutable
    pause
    exit /b 1
)

echo.
echo [5/5] Limpiando archivos temporales...
rmdir /s /q build
rmdir /s /q __pycache__

echo.
echo ========================================
echo    ¡Ejecutable creado exitosamente!
echo ========================================
echo.
echo El ejecutable se encuentra en: dist\RoadmapMatematicasDSIA.exe
echo.
echo Para ejecutar la aplicacion:
echo 1. Ve a la carpeta 'dist'
echo 2. Haz doble clic en 'RoadmapMatematicasDSIA.exe'
echo.
pause
