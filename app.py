"""Hal-3 Remote Control Interface - Flask application with WebSocket support."""

from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from config import SECRET_KEY, HOST, PORT, DEBUG, COMMANDS
from hal3 import Hal3System

app = Flask(__name__)
app.config["SECRET_KEY"] = SECRET_KEY
socketio = SocketIO(app, cors_allowed_origins="*")

system = Hal3System()


@app.route("/")
def index():
    return render_template("index.html", commands=COMMANDS)


@socketio.on("connect")
def handle_connect():
    emit("status_update", system.get_status())
    emit("log", {"message": "Connected to Hal-3 Remote Control", "type": "info"})


@socketio.on("command")
def handle_command(data):
    command = data.get("command", "")
    params = data.get("params", {})
    result = system.execute_command(command, params)
    emit("command_result", {"command": command, "result": result})
    emit("status_update", system.get_status(), broadcast=True)


@socketio.on("request_status")
def handle_status_request():
    emit("status_update", system.get_status())


@socketio.on("request_log")
def handle_log_request():
    emit("command_log", system.get_log())


if __name__ == "__main__":
    socketio.run(app, host=HOST, port=PORT, debug=DEBUG)
