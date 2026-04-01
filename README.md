@echo off

echo ======================================
echo AI JOB HUNTER INSTALLER
echo ======================================

echo Checking Python...

python --version >nul 2>&1

IF %ERRORLEVEL% NEQ 0 (

echo Python not found.
echo Downloading Python...

powershell -Command "Invoke-WebRequest https://www.python.org/ftp/python/3.12.4/python-3.12.4-amd64.exe -OutFile python_installer.exe"

echo Installing Python...

python_installer.exe /quiet InstallAllUsers=1 PrependPath=1

timeout /t 10

)

echo Installing libraries...

pip install google-genai
pip install playwright
pip install beautifulsoup4
pip install colorama

echo Installing browser...

playwright install

echo ======================================
echo INSTALL COMPLETE
echo ======================================

pause