@echo off
setlocal
chcp 65001 >nul
set "HERE=%~dp0"
set "PLACE="
if exist "%HERE%.venv-path" set /p PLACE=<"%HERE%.venv-path"
if defined PLACE if exist "%PLACE%\Scripts\pythonw.exe" goto found
set "PLACE=%HERE%.venv"
if exist "%PLACE%\Scripts\pythonw.exe" goto found
set "PLACE=%USERPROFILE%\.vivpro\venv"
if defined VIVPRO_HOME set "PLACE=%VIVPRO_HOME%\venv"
if exist "%PLACE%\Scripts\pythonw.exe" goto found

echo Vivpro is not set up on this computer yet.
choice /c YN /n /m "Run the setup now? [Y/N] "
if errorlevel 2 exit /b 2
call "%HERE%setup.bat"
exit /b %errorlevel%

:found
if /i "%~1"=="--console" goto console
if /i "%~1"=="--doctor" goto doctor
if /i "%~1"=="--version" goto doctor
start "" "%PLACE%\Scripts\pythonw.exe" "%HERE%run_vivpro.py" %*
exit /b 0

:console
"%PLACE%\Scripts\python.exe" "%HERE%run_vivpro.py" %2 %3 %4 %5 %6 %7 %8 %9
echo.
echo Vivpro ended with code %errorlevel%.
pause
exit /b 0

:doctor
"%PLACE%\Scripts\python.exe" "%HERE%run_vivpro.py" %*
exit /b %errorlevel%
