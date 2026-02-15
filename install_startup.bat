@echo off
cd /d "%~dp0"
echo Registering ZenerControl.exe to startup...
python server/install_startup.py
pause
