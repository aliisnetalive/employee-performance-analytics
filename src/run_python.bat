@echo off
REM This batch file starts the Python server
REM Update the path below with your Python installation path

set PYTHON_PATH=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe

if not exist "%PYTHON_PATH%" (
    echo Python not found at: %PYTHON_PATH%
    echo Please update PYTHON_PATH in this batch file
    pause
    exit /b 1
)

echo Starting Employee Performance Analytics API...
"%PYTHON_PATH%" run_server.py
pause
