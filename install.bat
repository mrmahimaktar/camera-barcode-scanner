@echo off
setlocal
cd /d "%~dp0"
title Camera Barcode Scanner - Installer
echo Installing project dependencies. Internet is required.
where py >nul 2>&1
if errorlevel 1 goto usepython
py -3 --version >nul 2>&1
if errorlevel 1 goto usepython
set "PY=py -3"
goto setup
:usepython
where python >nul 2>&1
if errorlevel 1 goto nopython
python --version >nul 2>&1
if errorlevel 1 goto nopython
set "PY=python"
:setup
%PY% -m venv .venv
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
echo.
echo Installation complete. Double-click start.bat to launch.
pause
exit /b 0
:nopython
echo Python was not found. Install Python 3.11 from python.org with Add Python to PATH enabled.
pause
exit /b 1
:failed
echo Installation failed. Check the messages above and your internet connection.
pause
exit /b 1
