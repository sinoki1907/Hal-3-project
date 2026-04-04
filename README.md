# HAL-3 Remote Control Interface

A real-time web-based remote control interface for the Hal-3 system, built with Flask and WebSocket communication.

## Features

- **Real-time control** via WebSocket (Flask-SocketIO)
- **D-Pad navigation** with directional movement controls
- **Keyboard support** - Arrow keys or WASD + Space to stop
- **System management** - Start, shutdown, reset, scan
- **Mode switching** - Manual, autonomous, patrol, standby
- **Speed control** slider with live feedback
- **Compass display** showing current heading
- **Live status dashboard** - state, battery, speed, CPU temp, uptime
- **Command log** with timestamped entries
- **Responsive design** - works on desktop and mobile
- **Touch support** for mobile devices

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Copy environment config
cp .env.example .env

# Run the server
python app.py
```

Open `http://localhost:5000` in your browser.

## Keyboard Controls

| Key | Action |
|-----|--------|
| `W` / `Arrow Up` | Move forward |
| `S` / `Arrow Down` | Move backward |
| `A` / `Arrow Left` | Turn left |
| `D` / `Arrow Right` | Turn right |
| `Space` | Emergency stop |

## Project Structure

```
.
├── app.py              # Flask app with WebSocket handlers
├── hal3.py             # Hal-3 system simulator
├── config.py           # Configuration and command definitions
├── templates/
│   └── index.html      # Remote control UI
├── static/
│   ├── css/style.css   # Dark theme styling
│   └── js/remote.js    # Client-side WebSocket logic
├── requirements.txt
└── .env.example
```

## Architecture

The interface uses a WebSocket connection for bidirectional communication between the browser and the Flask server. The `Hal3System` class simulates system state and processes commands, broadcasting status updates to all connected clients in real time.
