import os
import time
import sys
import logging
import asyncio
from pypresence import AioPresence
from dotenv import load_dotenv, set_key

load_dotenv()

# Default dummy ID or load from env
DEFAULT_ID = "123456789012345678"
CLIENT_ID = os.getenv("DISCORD_CLIENT_ID") or DEFAULT_ID
RPC = None
CONNECTED = False

def get_config_path():
    """Get the path to the .env file, handling frozen EXE context."""
    if getattr(sys, 'frozen', False):
        # Running as EXE -> file is next to EXE
        base_dir = os.path.dirname(sys.executable)
    else:
        # Running as script -> file is next to script
        base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, ".env")

async def update_config(new_id):
    global CLIENT_ID
    CLIENT_ID = new_id
    # Save to .env file for persistence
    env_path = get_config_path()
    
    # Ensure file exists before writing
    if not os.path.exists(env_path):
        with open(env_path, 'w') as f:
            f.write('')
            
    set_key(env_path, "DISCORD_CLIENT_ID", new_id)
    # Reconnect
    await close()
    return await connect()

async def connect():
    global RPC, CONNECTED, CLIENT_ID
    if CONNECTED:
        return True
        
    try:
        # If no client ID provided and default is dummy, warn
        if CLIENT_ID == DEFAULT_ID:
            logging.warning("Using dummy Discord Client ID. RPC might fail.")
            
        RPC = AioPresence(CLIENT_ID)
        await RPC.connect()
        CONNECTED = True
        print(f"Connected to Discord RPC with ID: {CLIENT_ID}")
        return True
    except Exception as e:
        print(f"Failed to connect to Discord RPC: {e}")
        CONNECTED = False
        RPC = None
        return False

async def update_presence(details="Idle", state="System OK", large_image="default", start=None):
    global RPC, CONNECTED
    if not CONNECTED:
        if not await connect():
            return False
            
    try:
        await RPC.update(
            details=details,
            state=state,
            large_image=large_image,
            start=start or time.time()
        )
        return True
    except Exception as e:
        print(f"Failed to update presence: {e}")
        CONNECTED = False 
        # try once to reconnect
        if await connect():
             try:
                await RPC.update(
                    details=details,
                    state=state,
                    large_image=large_image, 
                    start=start or time.time()
                )
                return True
             except:
                pass
        return False

async def close():
    global RPC, CONNECTED
    if RPC:
        try:
            await RPC.close()
        except:
            pass
    RPC = None
    CONNECTED = False
