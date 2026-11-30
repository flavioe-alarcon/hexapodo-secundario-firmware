@echo off
setlocal
cd /d "%~dp0"
title Graficador de Ensayos: Camara y Sensor de Gas - Tesis UTEC 2026
color 0B

echo =========================================================================
echo       GRAFICADOR Y ANALIZADOR DE ENSAYOS: CAMARA + SENSOR DE GAS
echo                      Tesis Mecatronica UTEC 2026
echo =========================================================================
echo.
echo Abriendo ventana para seleccionar el archivo CSV...
echo (telemetria_camara_gas_*.csv o registro_mision_hexapodo.csv)
echo.

python "%~dp0pruebas\integradas_camara_gas\graficar_camara_gas.py" %*

echo.
echo Proceso finalizado.
pause
