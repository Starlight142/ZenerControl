# Zener Control System - Quick Guide

## How to Get Started

### 1. Initial Setup
Double-click **`install_startup.bat`**. This will:
- Register `ZenerControl.exe` to start automatically when you turn on your PC.

### 2. Monitoring & Control
The server is now running as `ZenerControl.exe`.
- **To Open Dashboard**: Double-click **`Open Dashboard.url`**.
- **To Stop**: Double-click `stop_zener.bat`.

### 3. Mobile Setup (The "App" Part)
1. Make sure your phone is on the same Wi-Fi as your PC.
2. On your **Phone Browser**, type your PC's IP address followed by `:8000`.
   - Example: `192.168.1.15:8000`
   - *Tip: The server console (if visible) shows this IP.*
3. **Install as App**:
   - Tap browser menu -> **Add to Home Screen**.
   - This creates the Zener app icon on your phone. It works just like an APK app.

### 4. Updates
If you change any code in the `server` folder, double-click **`rebuild.bat`** to compile a new EXE.

## Files
- `ZenerControl.exe`: The main program.
- `server/`: Source code.
- `start.bat`: Manually start the program.
- `stop_zener.bat`: Stop the program.
