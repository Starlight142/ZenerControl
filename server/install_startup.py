import winreg
import os
import sys
from dotenv import load_dotenv

def add_to_startup(name, path):
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, name, 0, winreg.REG_SZ, f'"{path}"')
        winreg.CloseKey(key)
        print(f"Successfully added {name} to startup.")
    except Exception as e:
        print(f"Failed to add to startup: {e}")

if __name__ == "__main__":
    # Assuming this script is in server/ folder and EXE is in root Zener folder
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Go up one level to find the EXE
    root_dir = os.path.dirname(current_dir)
    exe_path = os.path.join(root_dir, "ZenerControl.exe")
    
    if os.path.exists(exe_path):
        print(f"Found EXE at: {exe_path}")
        add_to_startup("ZenerControl", exe_path)
    else:
        print(f"Error: Could not find {exe_path}")
        print("Please build the EXE first or ensure it is in the root 'Zener' folder.")
