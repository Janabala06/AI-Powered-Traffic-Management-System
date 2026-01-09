from flask import Flask, render_template, jsonify, request
from traffic_manager import TrafficManager
import os

app = Flask(__name__)
# Initialize Traffic Manager
traffic_system = TrafficManager()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify(traffic_system.get_status())

@app.route('/api/start', methods=['POST'])
def start_simulation():
    traffic_system.start_simulation()
    return jsonify({"message": "Simulation started", "status": "success"})

@app.route('/api/stop', methods=['POST'])
def stop_simulation():
    traffic_system.stop_simulation()
    return jsonify({"message": "Simulation stopped", "status": "success"})

@app.route('/api/reset', methods=['POST'])
def reset_simulation():
    traffic_system.reset_system()
    return jsonify({"message": "System reset", "status": "success"})

@app.route('/api/emergency', methods=['POST'])
def emergency_toggle():
    data = request.json
    status = data.get('status', False)
    # Optional: direction logic if we want to handle specific emergency routes
    traffic_system.set_emergency(status)
    return jsonify({"message": f"Emergency mode {'ON' if status else 'OFF'}", "status": "success"})

@app.route('/api/mode', methods=['POST'])
def set_mode():
    data = request.json
    mode = data.get('mode', 'manual')
    traffic_system.set_mode(mode)
    return jsonify({"message": f"Switched to {mode} mode", "status": "success"})

@app.route('/api/switch_signal', methods=['POST'])
def manual_switch():
    data = request.json
    direction = data.get('direction')
    traffic_system.force_switch_manual(direction)
    return jsonify({"message": f"Signal switched to {direction}", "status": "success"})

@app.route('/api/update_density', methods=['POST'])
def manual_update_density():
    # Helper for testing or if we want buttons to manually add cars
    # Not explicitly required by "buttons" list but good for demo
    pass 

if __name__ == '__main__':
    app.run(debug=True, port=5000)
