# Zener Control System

Control your PC from your mobile device with a premium dashboard, and showcase your status on Discord.

## Features
- **Real-time System Monitoring**: View CPU and RAM usage instantly.
- **Process Management**: Kill resource-heavy processes remotely.
- **Discord Rich Presence**: Update your Discord status with your PC's performance stats.
- **Mobile Access**: Works as a PWA (Installable Web App) on Android and iOS.
- **Auto-Startup**: Launches automatically with Windows.

## Installation

1. **Prerequisites**: Make sure Python is installed.

2. **Setup Dependencies**:
   Open a terminal in `server` folder and run:
   ```bash
   cd server
   python -m venv venv
   .\venv\Scripts\Activate
   pip install -r requirements.txt
   ```
   *(We have already done this step for you)*

3. **Configure Auto-Startup**:
   Run the startup script to add Zener to Windows start:
   ```bash
   cd server
   python install_startup.py
   ```

4. **Discord Integration** (Optional/Advanced):
   - Edit `server/.env` (create if needed) and add `DISCORD_CLIENT_ID=your_id`.
   - By default, it uses a generic ID.

## How to Use

1. **Start the Server**:
   Double-click `server/start_zener.bat`.
   Wait for the console window to appear.

2. **Connect from Mobile**:
   - Note the **URL** displayed in the console (e.g., `http://192.168.1.50:8000`).
   - Ensure your phone is on the **same Wi-Fi** as your PC.
   - Open that URL in Chrome/Safari on your phone.

3. **Install as App**:
   - On Android (Chrome): Tap **Menu** -> **Add to Home screen**.
   - It will install "Zener Control" as a native-feeling app.

## Troubleshooting
- **Cannot connect?**: Check if Windows Firewall is blocking Python. You may need to allow port 8000.
- **Discord not showing?**: Ensure the Discord desktop app is running on your PC.
- **"Access Denied" when killing processes?**: Some system processes cannot be killed without Admin rights. Run `start_zener.bat` as Administrator for full power.

## Why a PWA and not just an APK?
This system uses a Progressive Web App (PWA) approach. This means you get an app-like experience (icon on home screen, full screen, no browser bar) without needing to install a random .apk file, which is safer and easier to update.
