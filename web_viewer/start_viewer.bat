@echo off
REM Thingi10K STL Web Viewer - Start Script
echo ========================================
echo Thingi10K STL Web Viewer
echo ========================================
echo.
echo Starting server...
echo.

REM Check if Flask is installed
python -c "import flask" 2>nul
if errorlevel 1 (
    echo Flask not found. Installing dependencies...
    pip install flask
)

REM Start the server
cd /d "%~dp0"
python server.py

pause
