import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "hal3-remote-secret")
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", 5000))
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# Command definitions for the remote control
COMMANDS = {
    "movement": {
        "forward": {"label": "Forward", "icon": "arrow-up"},
        "backward": {"label": "Backward", "icon": "arrow-down"},
        "left": {"label": "Left", "icon": "arrow-left"},
        "right": {"label": "Right", "icon": "arrow-right"},
        "stop": {"label": "Stop", "icon": "stop-circle"},
    },
    "actions": {
        "start": {"label": "Start System", "icon": "play"},
        "shutdown": {"label": "Shutdown", "icon": "power-off"},
        "reset": {"label": "Reset", "icon": "rotate"},
        "scan": {"label": "Scan", "icon": "radar"},
    },
    "modes": ["manual", "autonomous", "patrol", "standby"],
}

# System status defaults
DEFAULT_STATUS = {
    "state": "offline",
    "mode": "standby",
    "battery": 100,
    "speed": 0,
    "heading": 0,
    "cpu_temp": 42.0,
    "uptime": 0,
}
