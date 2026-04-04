"""Hal-3 system simulator for the remote control interface."""

import time
import threading


class Hal3System:
    """Simulates the Hal-3 system state and responds to commands."""

    def __init__(self):
        self.state = "offline"
        self.mode = "standby"
        self.battery = 100.0
        self.speed = 0
        self.max_speed = 100
        self.heading = 0  # degrees, 0 = north
        self.cpu_temp = 42.0
        self.start_time = None
        self._lock = threading.Lock()
        self._command_log = []

    def get_status(self):
        with self._lock:
            uptime = 0
            if self.start_time:
                uptime = int(time.time() - self.start_time)
            return {
                "state": self.state,
                "mode": self.mode,
                "battery": round(self.battery, 1),
                "speed": self.speed,
                "heading": self.heading,
                "cpu_temp": round(self.cpu_temp, 1),
                "uptime": uptime,
            }

    def execute_command(self, command, params=None):
        """Execute a command and return the result."""
        params = params or {}
        with self._lock:
            result = self._process_command(command, params)
            self._command_log.append(
                {"command": command, "params": params, "time": time.time(), "result": result}
            )
            return result

    def _process_command(self, command, params):
        if command == "start":
            if self.state == "online":
                return {"ok": False, "message": "System already online"}
            self.state = "online"
            self.start_time = time.time()
            return {"ok": True, "message": "Hal-3 system started"}

        if command == "shutdown":
            self.state = "offline"
            self.speed = 0
            self.start_time = None
            return {"ok": True, "message": "Hal-3 system shut down"}

        if command == "reset":
            self.state = "online"
            self.mode = "standby"
            self.speed = 0
            self.heading = 0
            self.start_time = time.time()
            return {"ok": True, "message": "System reset complete"}

        if self.state != "online":
            return {"ok": False, "message": "System is offline. Start first."}

        if command == "forward":
            self.speed = min(self.speed + 10, self.max_speed)
            return {"ok": True, "message": f"Moving forward, speed: {self.speed}"}

        if command == "backward":
            self.speed = max(self.speed - 10, -self.max_speed // 2)
            return {"ok": True, "message": f"Moving backward, speed: {self.speed}"}

        if command == "left":
            self.heading = (self.heading - 15) % 360
            return {"ok": True, "message": f"Turning left, heading: {self.heading}°"}

        if command == "right":
            self.heading = (self.heading + 15) % 360
            return {"ok": True, "message": f"Turning right, heading: {self.heading}°"}

        if command == "stop":
            self.speed = 0
            return {"ok": True, "message": "Full stop"}

        if command == "scan":
            return {"ok": True, "message": "Environment scan initiated"}

        if command == "set_mode":
            mode = params.get("mode", "standby")
            valid_modes = ["manual", "autonomous", "patrol", "standby"]
            if mode not in valid_modes:
                return {"ok": False, "message": f"Invalid mode: {mode}"}
            self.mode = mode
            if mode == "standby":
                self.speed = 0
            return {"ok": True, "message": f"Mode set to {mode}"}

        if command == "set_speed":
            speed = params.get("speed", 0)
            self.speed = max(-self.max_speed // 2, min(int(speed), self.max_speed))
            return {"ok": True, "message": f"Speed set to {self.speed}"}

        return {"ok": False, "message": f"Unknown command: {command}"}

    def get_log(self, limit=20):
        with self._lock:
            return list(reversed(self._command_log[-limit:]))
