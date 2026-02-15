from fastapi import FastAPI, BackgroundTasks, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import asyncio
import system
import discord_client
import time
import sys
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Manage WebSocket connections
class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            await connection.send_json(message)

manager = ConnectionManager()
        
@app.get("/api/stats")
def get_stats():
    return system.get_stats()

@app.get("/api/processes")
def get_processes(limit: int = 50):
    return system.get_processes(limit)

@app.post("/api/kill/{pid}")
def kill_process(pid: int):
    success, msg = system.kill_process(pid)
    return {"success": success, "message": msg}

@app.post("/api/status")
async def update_status(details: str, state: str):
    await discord_client.update_presence(details=details, state=state)
    return {"message": "Status updated"}
    
class DiscordConfig(BaseModel):
    client_id: str

@app.post("/api/discord/config")
async def update_discord_config(config: DiscordConfig):
    success = await discord_client.update_config(config.client_id)
    return {"success": success, "message": "Updated Discord Client ID"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # push stats every second
            stats = system.get_stats()
            # Also update Discord if connected? Or maybe do that separate
            # discord_client.update_presence(f"CPU: {stats['cpu']}%", f"RAM: {stats['ram']['percent']}%")
            
            await websocket.send_json(stats)
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        manager.disconnect(websocket)

# Background task to update Discord status automatically?
@app.on_event("startup")
async def startup_event():
    # Print local IP for user convenience
    import socket
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        print(f"\n\n========================================================")
        print(f"  ZENER CONTROL SERVER RUNNING")
        print(f"  Access from Mobile: http://{ip}:8000")
        print(f"========================================================\n\n")
    except Exception:
        print("Could not determine local IP. Check network settings.")

    # connect only if we have a valid ID potentially, or just try
    await discord_client.connect()
    asyncio.create_task(update_discord_loop())

async def update_discord_loop():
    while True:
        try:
            stats = system.get_stats()
            # Ensure we have a valid large_image key or fallback
            await discord_client.update_presence(
                details=f"CPU: {stats['cpu']}% | RAM: {stats['ram']['percent']}%",
                state="System Monitor Active",
                large_image="zener_logo" 
            )
        except Exception as e:
            print(f"Discord loop error: {e}")
            
        await asyncio.sleep(15)  # Discord rate limits are strict (15s usually recommended)

# Handle static files for both development and PyInstaller
if getattr(sys, 'frozen', False):
    base_dir = sys._MEIPASS
else:
    base_dir = os.path.dirname(os.path.abspath(__file__))

static_path = os.path.join(base_dir, "static")
app.mount("/", StaticFiles(directory=static_path, html=True), name="static")

def start_server():
    import uvicorn
    # Use 0.0.0.0 to listen on all interfaces so mobile can connect
    # Run synchronously since this is in a thread
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")

def open_browser_app():
    import subprocess
    import shutil
    
    url = "http://localhost:8000"
    
    # Try to find Edge or Chrome
    # Common Windows paths
    browser_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
    ]
    
    browser_exe = None
    for path in browser_paths:
        if os.path.exists(path):
            browser_exe = path
            break
            
    if not browser_exe:
        # Fallback to default browser (regular tab)
        import webbrowser
        webbrowser.open(url)
        print("Could not find Edge or Chrome for App Mode. Opened in default browser.")
        return

    # User data dir to ensure it opens as a standalone app instance if needed, 
    # but usually --app is enough.
    # Note: Using default profile allows access to saved passwords etc if needed.
    
    try:
        subprocess.Popen([browser_exe, f"--app={url}"])
    except Exception as e:
        print(f"Failed to launch browser app: {e}")

if __name__ == "__main__":
    import threading
    
    # Start FastAPI in a background thread
    t = threading.Thread(target=start_server, daemon=True)
    t.start()
    
    # Give it a moment to boot
    time.sleep(2)
    
    print("\n---------------------------------------------------------")
    print("Launching Zener Control Interface...")
    print("Close this console window to stop the server.")
    print("---------------------------------------------------------\n")
    
    # Open the UI
    open_browser_app()
    
    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        pass
