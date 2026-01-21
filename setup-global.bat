@echo off
setlocal enabledelayedexpansion

REM ============================================================
REM Crew Global Installation Script (Windows)
REM Installs MCP servers + /crew commands globally
REM ============================================================

echo.
echo ============================================================
echo   Crew Global Installation
echo ============================================================
echo.

set "SCRIPT_DIR=%~dp0"
set "SCRIPT_DIR=%SCRIPT_DIR:~0,-1%"

REM Check Python
where python >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.8+
    echo   Download: https://www.python.org/downloads/
    goto :error
)

REM Run Python setup script
python "%SCRIPT_DIR%\setup-global.py" %*
if errorlevel 1 goto :error

goto :end

:error
echo.
echo Installation failed.
pause
exit /b 1

:end
pause
exit /b 0
