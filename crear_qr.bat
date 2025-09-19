@echo off
REM Creador de QR - Acceso directo para Windows
REM ==========================================

setlocal
cd /d "%~dp0"

echo.
echo ========================================
echo    CREADOR DE CODIGOS QR PERMANENTES
echo ========================================
echo.

REM Verificar si se pasaron argumentos
if "%1"=="" (
    echo No se especificaron URLs.
    echo.
    echo USO:
    echo   crear_qr.bat "https://www.ejemplo.com"
    echo   crear_qr.bat "https://site1.com" "https://site2.com"
    echo.
    echo O ejecuta: python qr_interactivo.py para modo interactivo
    echo.
    pause
    exit /b 1
)

REM Ejecutar el script de Python con todos los argumentos
".venv\Scripts\python.exe" creador_qr.py %*

echo.
echo ========================================
echo Presiona cualquier tecla para continuar...
pause >nul