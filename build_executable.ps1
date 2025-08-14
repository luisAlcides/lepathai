# Roadmap Matematicas DS IA - Builder (PowerShell)
# Ejecutar como: powershell -ExecutionPolicy Bypass -File build_executable.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Roadmap Matematicas DS IA - Builder" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar Python
Write-Host "[1/5] Verificando Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python encontrado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python no está instalado o no está en el PATH" -ForegroundColor Red
    Write-Host "Por favor instala Python 3.8+ desde https://python.org" -ForegroundColor Red
    Read-Host "Presiona Enter para salir"
    exit 1
}

# Instalar dependencias
Write-Host ""
Write-Host "[2/5] Instalando dependencias..." -ForegroundColor Yellow
try {
    pip install -r requirements.txt
    Write-Host "Dependencias instaladas correctamente" -ForegroundColor Green
} catch {
    Write-Host "ERROR: No se pudieron instalar las dependencias" -ForegroundColor Red
    Read-Host "Presiona Enter para salir"
    exit 1
}

# Instalar PyInstaller
Write-Host ""
Write-Host "[3/5] Instalando PyInstaller..." -ForegroundColor Yellow
try {
    pip install pyinstaller
    Write-Host "PyInstaller instalado correctamente" -ForegroundColor Green
} catch {
    Write-Host "ERROR: No se pudo instalar PyInstaller" -ForegroundColor Red
    Read-Host "Presiona Enter para salir"
    exit 1
}

# Crear ejecutable
Write-Host ""
Write-Host "[4/5] Creando ejecutable..." -ForegroundColor Yellow
try {
    pyinstaller roadmap_app.spec --clean
    Write-Host "Ejecutable creado correctamente" -ForegroundColor Green
} catch {
    Write-Host "ERROR: No se pudo crear el ejecutable" -ForegroundColor Red
    Read-Host "Presiona Enter para salir"
    exit 1
}

# Limpiar archivos temporales
Write-Host ""
Write-Host "[5/5] Limpiando archivos temporales..." -ForegroundColor Yellow
if (Test-Path "build") { Remove-Item -Recurse -Force "build" }
if (Test-Path "__pycache__") { Remove-Item -Recurse -Force "__pycache__" }
Write-Host "Limpieza completada" -ForegroundColor Green

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "    ¡Ejecutable creado exitosamente!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "El ejecutable se encuentra en: dist\RoadmapMatematicasDSIA.exe" -ForegroundColor Yellow
Write-Host ""
Write-Host "Para ejecutar la aplicación:" -ForegroundColor White
Write-Host "1. Ve a la carpeta 'dist'" -ForegroundColor White
Write-Host "2. Haz doble clic en 'RoadmapMatematicasDSIA.exe'" -ForegroundColor White
Write-Host ""

Read-Host "Presiona Enter para salir"
