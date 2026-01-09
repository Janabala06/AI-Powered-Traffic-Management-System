document.addEventListener('DOMContentLoaded', () => {
    // Buttons
    const btnStart = document.getElementById('btn-start');
    const btnStop = document.getElementById('btn-stop');
    const btnReset = document.getElementById('btn-reset');
    const btnEmergency = document.getElementById('btn-emergency');
    const btnManual = document.getElementById('btn-manual');
    const btnAI = document.getElementById('btn-ai');

    // Status Elements
    const statusText = document.getElementById('system-status-text');
    const statusDot = document.querySelector('.status-dot');
    const manualControls = document.getElementById('manual-controls');

    // Stats
    const statGreen = document.getElementById('stat-green');
    const statTime = document.getElementById('stat-time');
    const statMode = document.getElementById('stat-mode');

    let pollingInterval = null;
    let emergencyState = false;

    // --- API Interactions ---

    async function apiCall(endpoint, method = 'GET', body = null) {
        try {
            const options = {
                method: method,
                headers: { 'Content-Type': 'application/json' }
            };
            if (body) options.body = JSON.stringify(body);

            const res = await fetch(endpoint, options);
            return await res.json();
        } catch (err) {
            console.error("API Error:", err);
            return null;
        }
    }

    // --- Logic ---

    function startPolling() {
        if (pollingInterval) return;
        pollingInterval = setInterval(updateStatus, 1000);
        statusDot.classList.add('active');
        statusText.textContent = "Simulation Running";
        console.log("Polling started");
    }

    function stopPolling() {
        if (pollingInterval) clearInterval(pollingInterval);
        pollingInterval = null;
        statusDot.classList.remove('active');
        statusText.textContent = "Simulation Stopped";
        console.log("Polling stopped");
    }

    async function updateStatus() {
        const data = await apiCall('/api/status');
        if (!data) return;

        // Update Stats
        statGreen.textContent = data.current_green;
        statTime.textContent = data.time_elapsed + 's' + (data.mode === 'ai' ? ` / ${data.green_time_limit}s` : '');
        statMode.textContent = data.emergency ? "EMERGENCY" : data.mode.toUpperCase();

        // Update Signals UI
        updateSignalUI("north", data.current_green === "North");
        updateSignalUI("south", data.current_green === "South");
        updateSignalUI("east", data.current_green === "East");
        updateSignalUI("west", data.current_green === "West");

        // Update Densities UI
        updateDensityUI("north", data.densities['North']);
        updateDensityUI("south", data.densities['South']);
        updateDensityUI("east", data.densities['East']);
        updateDensityUI("west", data.densities['West']);

        // Update Emergency Button State
        if (data.emergency !== emergencyState) {
            emergencyState = data.emergency;
            if (emergencyState) {
                btnEmergency.classList.add('active');
                btnEmergency.textContent = "🚑 EMERGENCY MODE: ON";
            } else {
                btnEmergency.classList.remove('active');
                btnEmergency.textContent = "🚑 EMERGENCY MODE: OFF";
            }
        }
    }

    function updateSignalUI(direction, isGreen) {
        const box = document.getElementById(`signal-${direction}`);
        const red = box.querySelector('.red');
        const yellow = box.querySelector('.yellow'); // Not using yellow logic for simplicity in mvp, but can add
        const green = box.querySelector('.green');

        // Reset
        red.classList.remove('active');
        yellow.classList.remove('active');
        green.classList.remove('active');

        if (isGreen) {
            green.classList.add('active');
        } else {
            red.classList.add('active');
        }
    }

    function updateDensityUI(direction, value) {
        const fill = document.getElementById(`density-${direction}`);
        const text = document.getElementById(`val-${direction}`);

        let color = '#58a6ff'; // Blueish
        if (value > 40) color = '#d29922'; // Yellow/Orange
        if (value > 70) color = '#da3633'; // Red

        fill.style.width = `${value}%`;
        fill.style.backgroundColor = color;
        text.textContent = `${value}%`;
    }

    // --- Event Listeners ---

    btnStart.addEventListener('click', async () => {
        await apiCall('/api/start', 'POST');
        startPolling();
    });

    btnStop.addEventListener('click', async () => {
        await apiCall('/api/stop', 'POST');
        stopPolling();
    });

    btnReset.addEventListener('click', async () => {
        await apiCall('/api/reset', 'POST');
        updateStatus(); // Immediate update
    });

    btnEmergency.addEventListener('click', async () => {
        const newState = !emergencyState;
        await apiCall('/api/emergency', 'POST', { status: newState });
        // Status update will happen on next poll or we can force it
        setTimeout(updateStatus, 100);
    });

    btnManual.addEventListener('click', async () => {
        await apiCall('/api/mode', 'POST', { mode: 'manual' });
        btnManual.classList.add('active-mode');
        btnAI.classList.remove('active-mode');
        manualControls.style.display = 'block';
    });

    btnAI.addEventListener('click', async () => {
        await apiCall('/api/mode', 'POST', { mode: 'ai' });
        btnAI.classList.add('active-mode');
        btnManual.classList.remove('active-mode');
        manualControls.style.display = 'none';
        // Ensure simulation is running if AI is on
        if (!pollingInterval) {
            await apiCall('/api/start', 'POST');
            startPolling();
        }
    });

    // Manual Switch Global Function
    window.manualSwitch = async (direction) => {
        await apiCall('/api/switch_signal', 'POST', { direction: direction });
        setTimeout(updateStatus, 50);
    };

    // Extra Buttons
    document.getElementById('btn-refresh-density').addEventListener('click', updateStatus);
    document.getElementById('btn-view-signals').addEventListener('click', () => {
        alert("Signal Log:\nSee real-time visualization on the dashboard.");
    });

    // Initial check
    updateStatus();

    // Auto-start polling if server says running
    apiCall('/api/status').then(data => {
        if (data) {
            statusText.textContent = "System Connected";
            if (data.running) startPolling();
        } else {
            statusText.textContent = "Connection Error";
        }
    });
});
