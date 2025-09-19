@echo off
REM Creador de QR Interactivo - Acceso directo para Windows
REM ======================================================

setlocal
cd /d "%~dp0"

echo.
echo ========================================
echo    CREADOR QR INTERACTIVO
echo ========================================
echo.

REM Ejecutar el script interactivo
".venv\Scripts\python.exe" qr_interactivo.py

echo.
echo ========================================
echo Presiona cualquier tecla para salir...
pause >nul