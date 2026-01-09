import time
import random
import threading
from threading import Lock

class TrafficManager:
    def __init__(self):
        self.lock = Lock()
        self.running = False
        self.simulation_thread = None
        self.mode = "manual"  # 'ai', 'manual', 'emergency'
        
        # Traffic State
        # Directions: 'North', 'South', 'East', 'West'
        self.directions = ['North', 'South', 'East', 'West']
        self.densities = {d: 0 for d in self.directions}
        self.green_times = {d: 10 for d in self.directions}
        
        # Signal State: Which direction is currently GREEN
        self.current_green = 0  # Index in self.directions
        self.time_elapsed = 0
        
        # Emergency Override
        self.emergency_mode = False
        self.emergency_direction = None

    def start_simulation(self):
        if not self.running:
            self.running = True
            self.simulation_thread = threading.Thread(target=self._run_loop, daemon=True)
            self.simulation_thread.start()

    def stop_simulation(self):
        self.running = False

    def reset_system(self):
        with self.lock:
            self.densities = {d: 0 for d in self.directions}
            self.current_green = 0
            self.time_elapsed = 0
            self.mode = "manual"
            self.emergency_mode = False

    def set_mode(self, mode):
        with self.lock:
            self.mode = mode

    def set_emergency(self, status, direction=None):
        with self.lock:
            self.emergency_mode = status
            self.emergency_direction = direction
            if status:
                # Force green immediately for emergency direction if specified, 
                # or just hold current if generic (assumed North for generic demo if not specified)
                target = direction if direction else "North"
                if target in self.directions:
                    self.current_green = self.directions.index(target)

    def _run_loop(self):
        while self.running:
            with self.lock:
                # 1. Simulate Incoming Traffic (Randomly increase density)
                # In a real system, this would be OpenCV detection
                for d in self.directions:
                    # Randomly add 0-2 vehicles occasionally
                    if random.random() < 0.3:
                        self.densities[d] += random.randint(0, 2)
                        if self.densities[d] > 100: self.densities[d] = 100 # Cap

                # 2. Manage Signals based on Mode
                if self.emergency_mode:
                    # Logic is handled in set_emergency mainly, just hold state here
                    pass
                
                elif self.mode == "ai":
                    self._ai_logic()
                
                else: # Manual Mode - Basic round robin with fixed time if not manually switched
                    # For this demo, manual mode means the USER switches signals via UI, 
                    # but we can implement a fallback basic timer if user is inactive, or just wait.
                    # Let's simple advance timer.
                    self._manual_timer_logic()

                # 3. Decrease density for Green Light direction (simulating flow)
                current_dir = self.directions[self.current_green]
                if self.densities[current_dir] > 0:
                     # Flow rate: 1 vehicle per second roughly
                     self.densities[current_dir] -= 1

            time.sleep(1)

    def _ai_logic(self):
        # AI Algorithm: "Adaptive Traffic Signal Control"
        # 1. Calculate ideal green time based on density
        # Formula: Green Time = Base + (Density * Factor)
        # 2. If time_elapsed > calculated_green_time, switch to next busiest or round-robin
        
        current_dir = self.directions[self.current_green]
        density = self.densities[current_dir]
        
        # Adaptive Calculation
        # Min 5s, Max 60s
        calculated_time = max(5, min(60, int(5 + (density * 0.5))))
        self.green_times[current_dir] = calculated_time
        
        self.time_elapsed += 1
        
        if self.time_elapsed >= calculated_time:
            self._switch_signal_ai()

    def _switch_signal_ai(self):
        # AI Logic to pick NEXT green:
        # Pick the direction with the Highest Density
        # But ensure we don't just starve others (Round robin with priority?)
        # For this "Smart" system, let's look for max density among the waiting ones.
        
        max_density = -1
        next_green = -1
        
        # Check others
        for i in range(4):
            if i == self.current_green: continue
            
            d_name = self.directions[i]
            if self.densities[d_name] > max_density:
                max_density = self.densities[d_name]
                next_green = i
        
        # If all empty, just rotate
        if next_green == -1:
             next_green = (self.current_green + 1) % 4

        self.current_green = next_green
        self.time_elapsed = 0

    def _manual_timer_logic(self):
        # Even in manual mode, we might auto-switch if the user hasn't intervened?
        # Requirement says "Manual override via UI buttons", implies user controls switching.
        # But let's keep a failsafe max timer so it doesn't get stuck forever if user forgets.
        # OR: Just count up and let user switch.
        self.time_elapsed += 1

    def force_switch_manual(self, direction):
        with self.lock:
            if direction in self.directions:
                self.current_green = self.directions.index(direction)
                self.time_elapsed = 0

    def get_status(self):
        with self.lock:
            return {
                "running": self.running,
                "mode": self.mode,
                "emergency": self.emergency_mode,
                "densities": self.densities,
                "current_green": self.directions[self.current_green],
                "time_elapsed": self.time_elapsed,
                "green_time_limit": self.green_times[self.directions[self.current_green]] if self.mode == 'ai' else "Manual"
            }
