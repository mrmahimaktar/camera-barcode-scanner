@echo off
setlocal
cd /d "%~dp0"
title Camera Barcode Scanner
if not exist ".venv\Scripts\python.exe" (
  echo Please run install.bat first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" server.py
pause
