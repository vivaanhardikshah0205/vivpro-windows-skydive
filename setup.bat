@echo off
setlocal
title Vivpro setup
chcp 65001 >nul
cd /d "%~dp0"
set "TRIED="

:find
set "PYTHON312="
py -3.12 -c "import sys" >nul 2>nul
if not errorlevel 1 set "PYTHON312=py -3.12"
if defined PYTHON312 goto start
python -c "import sys; sys.exit(sys.version_info[:2] != (3, 12))" >nul 2>nul
if not errorlevel 1 set "PYTHON312=python"
if defined PYTHON312 goto start
if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" set PYTHON312="%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if defined PYTHON312 goto start

echo.
echo Vivpro needs Python 3.12 (64-bit), and this computer does not have it.
echo You can install it with this command, or from https://www.python.org/downloads/
echo.
echo     winget install --id Python.Python.3.12 -e
echo.
if defined TRIED goto failed
echo %* | findstr /i /c:"--yes" >nul && goto failed
where winget >nul 2>nul || goto failed
choice /c YN /n /m "Install Python 3.12 with winget now? [Y/N] "
if errorlevel 2 goto failed
set "TRIED=1"
winget install --id Python.Python.3.12 -e
goto find

:start
%PYTHON312% "%~dp0scripts\bootstrap.py" %*
set "RESULT=%errorlevel%"
goto end

:failed
set "RESULT=2"

:end
echo %* | findstr /i /c:"--yes" /c:"--dry-run" >nul && exit /b %RESULT%
echo.
pause
exit /b %RESULT%
