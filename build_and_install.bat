@echo off
cd /d "%~dp0"
echo Building Zener Control...
cd server
python -m venv venv
call venv\Scripts\activate.bat
echo Installing dependencies...
pip install -r requirements.txt
pip install pyinstaller Pillow
echo Building EXE...
venv\Scripts\python.exe -m PyInstaller --clean --onefile --name "ZenerControl" --add-data "static;static" --icon "static/icon.png" main.py
echo Moving EXE...
cd ..
move server\dist\ZenerControl.exe .
echo Build Complete!
pause
