# Smart AI-Based Traffic Management System
## Execution Guide

### Prerequisites
- Python 3.x installed
- Pip installed

### Installation
1. Open a terminal in the project directory.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
1. Run the Flask Server:
   ```bash
   python app.py
   ```
2. You should see output indicating the server is running on `http://127.0.0.1:5000`.

### Using the Dashboard
1. Open your browser and navigate to `http://127.0.0.1:5000`.
2. **Start Simulation**: Click the "Start Simulation" button to begin traffic flow.
3. **Observe**: Watch the density bars change and signals switch automatically in "AI Mode".
4. **Manual Control**: Switch to "Manual Mode" and use the "Force" buttons to change signals.
5. **Emergency**: Toggle "Emergency Mode" and see the system prioritize the emergency route.

### Troubleshooting
- If the browser doesn't load, ensure port 5000 is free.
- Check the terminal for any Python errors.
