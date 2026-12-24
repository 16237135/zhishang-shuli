@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title HuaJian Converter Launcher

echo ============================================================
echo   HuaJian E-Book Converter - local helper launcher
echo ============================================================
echo.

rem ---------- Detect Python 3 ----------
set "PYCMD="
py -3 --version >nul 2>&1 && set "PYCMD=py -3"
if not defined PYCMD (
  python --version >nul 2>&1 && set "PYCMD=python"
)
if not defined PYCMD (
  echo [ERROR] Python 3 was not found.
  echo Install Python 3.8+ and tick "Add python.exe to PATH",
  echo or just double-click converter.html for demo mode.
  echo.
  pause
  exit /b 1
)
echo [1/3] Python:
%PYCMD% --version
echo.

rem ---------- Check required files ----------
if not exist "%~dp0convert_server.py" (
  echo [ERROR] convert_server.py was not found next to this bat.
  pause
  exit /b 1
)
if not exist "%~dp0converter.html" (
  echo [ERROR] converter.html was not found next to this bat.
  pause
  exit /b 1
)

rem ---------- Start helper minimized ----------
echo [2/3] Starting helper in a minimized window ...
start "HuaJian Converter Helper" /min cmd /c "%PYCMD% convert_server.py"

rem ---------- Wait briefly then open page ----------
echo [3/3] Opening converter page ...
ping -n 3 127.0.0.1 >nul
start "" "converter.html"

echo.
echo Page opened in your default browser.
echo - If the badge shows DEMO, wait a few seconds; the page auto-connects.
echo - Helper health check: http://127.0.0.1:8765/api/health
echo - Close the minimized "HuaJian Converter Helper" window to stop the service.
echo.
pause
