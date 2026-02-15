@echo off
cd server
.\venv\Scripts\python.exe -m PyInstaller --clean --onefile --name "ZenerControl" --add-data "static;static" --icon "static/icon.png" main.py
if %ERRORLEVEL% NEQ 0 (
    echo Build failed!
    pause
    exit /b %ERRORLEVEL%
)
echo Build success!
move dist\ZenerControl.exe ..\ZenerControl.exe
echo ZenerControl.exe has been updated.
pause
