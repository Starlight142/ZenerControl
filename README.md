# ⚡ Zener Control

> **The modern PC controller for your phone.**
> Monitor stats, kill processes, and customize your status directly from your mobile device.

![Zener Screenshot](server/static/icon.png)

## ✨ Features

- **📱 Mobile Dashboard**: Clean, dark-themed control panel that works like a native app.
- **⚡ Real-time Stats**: Live CPU & RAM usage updates via WebSocket.
- **🛑 Process Killer**: Remotely terminate resource-heavy applications.
- **🎮 Discord Rich Presence**: Show off your PC status with "Playing Zener Control" (customizable!).
- **🚀 Native Desktop App**: Runs as a sleek, borderless window on your PC.

## 🛠️ Installation

### Quick Start (Pre-built)
1.  Download the latest release.
2.  Run `ZenerControl.exe`.
3.  Connect your phone to the same Wi-Fi.
4.  Open `http://<YOUR_PC_IP>:8000` on your phone.

### Build from Source
1.  Clone this repository:
    ```bash
    git clone https://github.com/yourusername/ZenerControl.git
    cd ZenerControl
    ```
2.  Run the build script:
    ```cmd
    build_and_install.bat
    ```
3.  The executable will be created in the root folder.

## 📱 Mobile App Setup
1.  Open Chrome/Safari on your phone.
2.  Navigate to your PC's IP address (shown in the Zener console).
3.  Tap **Menu** -> **Add to Home Screen**.
4.  Launch it like a native app!

## ⚙️ Configuration
- **Discord Status**: Click the ⚙️ icon in the dashboard to set your Discord Application ID.
- **Startup**: Run `install_startup.bat` to launch Zener automatically with Windows.

## 📄 License
MIT License. Free to use and modify.
