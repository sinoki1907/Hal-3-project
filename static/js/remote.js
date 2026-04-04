const socket = io();

// DOM elements
const connectionBadge = document.getElementById("connection-badge");
const connectionText = document.getElementById("connection-text");
const logContainer = document.getElementById("log-container");
const speedDisplay = document.getElementById("speed-display");
const speedSlider = document.getElementById("speed-slider");
const compassNeedle = document.getElementById("compass-needle");

// Status elements
const statusState = document.getElementById("status-state");
const statusMode = document.getElementById("status-mode");
const statusBattery = document.getElementById("status-battery");
const statusSpeed = document.getElementById("status-speed");
const statusHeading = document.getElementById("status-heading");
const statusTemp = document.getElementById("status-temp");
const statusUptime = document.getElementById("status-uptime");

// Connection handling
socket.on("connect", () => {
    connectionBadge.classList.add("connected");
    connectionText.textContent = "Connected";
    addLog("Connected to Hal-3", "info");
});

socket.on("disconnect", () => {
    connectionBadge.classList.remove("connected");
    connectionText.textContent = "Disconnected";
    addLog("Connection lost", "error");
});

// Status updates
socket.on("status_update", (data) => {
    updateStatus(data);
});

// Command results
socket.on("command_result", (data) => {
    const type = data.result.ok ? "success" : "error";
    addLog(`[${data.command}] ${data.result.message}`, type);
});

function updateStatus(data) {
    statusState.textContent = data.state;
    statusState.className = "status-value " + data.state;

    statusMode.textContent = data.mode;
    statusBattery.textContent = data.battery + "%";
    statusBattery.className = "status-value" + (data.battery < 20 ? " warning" : "");

    statusSpeed.textContent = data.speed;
    speedDisplay.textContent = data.speed;
    speedSlider.value = data.speed;

    statusHeading.textContent = data.heading + "\u00b0";
    statusTemp.textContent = data.cpu_temp + "\u00b0C";
    statusTemp.className = "status-value" + (data.cpu_temp > 70 ? " warning" : "");

    statusUptime.textContent = formatUptime(data.uptime);

    // Update compass
    compassNeedle.style.transform = `rotate(${data.heading}deg)`;

    // Update mode buttons
    document.querySelectorAll(".mode-btn").forEach((btn) => {
        btn.classList.toggle("active", btn.dataset.mode === data.mode);
    });
}

function formatUptime(seconds) {
    if (seconds === 0) return "--:--";
    const h = Math.floor(seconds / 3600);
    const m = Math.floor((seconds % 3600) / 60);
    const s = seconds % 60;
    if (h > 0) return `${h}h ${m}m`;
    return `${m}m ${s}s`;
}

// Send commands
function sendCommand(command, params) {
    socket.emit("command", { command, params: params || {} });
}

// D-Pad buttons
document.querySelectorAll(".dpad-btn").forEach((btn) => {
    btn.addEventListener("mousedown", () => {
        sendCommand(btn.dataset.cmd);
        btn.classList.add("active");
    });
    btn.addEventListener("mouseup", () => btn.classList.remove("active"));
    btn.addEventListener("mouseleave", () => btn.classList.remove("active"));

    // Touch support
    btn.addEventListener("touchstart", (e) => {
        e.preventDefault();
        sendCommand(btn.dataset.cmd);
        btn.classList.add("active");
    });
    btn.addEventListener("touchend", () => btn.classList.remove("active"));
});

// Action buttons
document.querySelectorAll(".action-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
        sendCommand(btn.dataset.cmd);
    });
});

// Mode buttons
document.querySelectorAll(".mode-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
        sendCommand("set_mode", { mode: btn.dataset.mode });
    });
});

// Speed slider
speedSlider.addEventListener("input", () => {
    speedDisplay.textContent = speedSlider.value;
});
speedSlider.addEventListener("change", () => {
    sendCommand("set_speed", { speed: parseInt(speedSlider.value) });
});

// Keyboard controls
const KEY_MAP = {
    ArrowUp: "forward",
    ArrowDown: "backward",
    ArrowLeft: "left",
    ArrowRight: "right",
    " ": "stop",
    w: "forward",
    s: "backward",
    a: "left",
    d: "right",
};

const activeKeys = new Set();

document.addEventListener("keydown", (e) => {
    const cmd = KEY_MAP[e.key];
    if (cmd && !activeKeys.has(e.key)) {
        e.preventDefault();
        activeKeys.add(e.key);
        sendCommand(cmd);
        const btn = document.querySelector(`.dpad-btn[data-cmd="${cmd}"]`);
        if (btn) btn.classList.add("active");
    }
});

document.addEventListener("keyup", (e) => {
    const cmd = KEY_MAP[e.key];
    if (cmd) {
        activeKeys.delete(e.key);
        const btn = document.querySelector(`.dpad-btn[data-cmd="${cmd}"]`);
        if (btn) btn.classList.remove("active");
    }
});

// Log
function addLog(message, type) {
    const entry = document.createElement("div");
    entry.className = "log-entry " + (type || "");
    const time = new Date().toLocaleTimeString();
    entry.innerHTML = `<span class="log-time">${time}</span> ${message}`;
    logContainer.prepend(entry);

    // Keep log manageable
    while (logContainer.children.length > 50) {
        logContainer.removeChild(logContainer.lastChild);
    }
}

// Periodic status refresh
setInterval(() => {
    if (socket.connected) {
        socket.emit("request_status");
    }
}, 3000);
