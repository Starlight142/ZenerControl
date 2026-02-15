import psutil
import platform
import socket
import os

def get_system_info():
    """Returns basic system info."""
    return {
        "os": platform.system(),
        "release": platform.release(),
        "hostname": socket.gethostname(),
        "ip": socket.gethostbyname(socket.gethostname())
    }

def get_stats():
    """Returns dynamic system stats (CPU, RAM)."""
    cpu_percent = psutil.cpu_percent(interval=None)
    memory = psutil.virtual_memory()
    
    return {
        "cpu": cpu_percent,
        "ram": {
            "percent": memory.percent,
            "used": memory.used,
            "total": memory.total
        }
    }

def get_processes(limit=50):
    """Returns top processes by CPU usage."""
    procs = []
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            p_info = p.info
            # Calculate CPU percent explicitly if needed, but 'cpu_percent' attribute does it for us
            # Note: first call to cpu_percent is 0.0, subsequent calls work.
            # We rely on psutil's internal state or use oneshot
            with p.oneshot():
                 procs.append(p.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
            
    # Sort by CPU usage
    procs.sort(key=lambda x: x.get('cpu_percent') or 0, reverse=True)
    return procs[:limit]

def kill_process(pid):
    """Kills a process by PID."""
    try:
        p = psutil.Process(pid)
        p.terminate()
        return True, "Terminated successfully"
    except psutil.NoSuchProcess:
        return False, "Process not found"
    except psutil.AccessDenied:
        return False, "Access denied"
    except Exception as e:
        return False, str(e)
