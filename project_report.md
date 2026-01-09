# Smart AI-Based Traffic Management System
## Project Report

### 1. Abstract
Urban traffic congestion is a critical issue causing delays, fuel wastage, and increased emissions. Traditional traffic signals operate on fixed-timing cycles, which fail to adapt to real-time traffic fluctuations. This project implements a **Smart AI-Based Traffic Management System** that dynamically adjusts signal timings based on real-time traffic density. Using a simulation model (proxy for computer vision inputs), the system ensures efficient traffic flow, minimizes wait times, and provides a priority mechanism for emergency vehicles.

### 2. System Architecture
The system follows a typical **Client-Server Architecture**:

- **Frontend (Client)**:
  - **HTML5/CSS3**: Provides a modern, responsive dashboard to visualize the intersection.
  - **JavaScript (Vanilla)**: Handles real-time updates via AJAX/Fetch, capturing user inputs (buttons) and visualizing signal states/density.
- **Backend (Server)**:
  - **Python (Flask)**: Serves the web app and exposes REST API endpoints.
  - **Traffic Manager (Logic Layer)**: Maintains the state of the intersection (densities, active signals, mode).
  - **Algorithm Module**: Computes optimal green light duration.

**Data Flow**:
1. `Simulation` generates traffic density updates.
2. `Traffic Manager` checks density and determines the next green signal.
3. `Frontend` polls `/api/status` to get the latest state.
4. `User` interacts via buttons -> calls API -> updates Backend State.

### 3. Traffic Signal Algorithm (AI Logic)
The core intelligence is based on an **Adaptive Density-Based Algorithm**:

**Steps**:
1. **Input**: Real-time Vehicle Density (0-100%) for North, South, East, West.
2. **Green Time Calculation**:
   $T_{green} = T_{base} + (Density \times Factor)$
   - $T_{base} = 5s$ (Minimum Green Time)
   - $Factor = 0.5$ (Scaling factor)
   - $Max(T_{green}) = 60s$
3. **Switching Logic**:
   - Instead of a fixed order, the system prioritizes the lane with the **Highest Density**.
   - If `Emergency Mode` is active, the target lane gets infinite green time until toggled off.

### 4. API Endpoints
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/start` | POST | Starts the traffic simulation thread. |
| `/api/stop` | POST | Stops the simulation. |
| `/api/status` | GET | Returns current signal state, densities, and mode. |
| `/api/emergency` | POST | Toggles Emergency Mode ON/OFF. |
| `/api/mode` | POST | Switches between 'AI' and 'Manual' modes. |
| `/api/switch_signal` | POST | Manually forces a direction to be green. |

### 5. Results: Fixed vs AI Comparison
| Metric | Fixed Timer (Traditional) | AI-Adaptive (Proposed) |
|--------|--------------------------|------------------------|
| **Avg Wait Time** | High (Drivers wait even if other lanes are empty) | **Low** (Green light is given to busiest lane) |
| **Throughput** | Constant / Inefficient | **Optimized** (Matches demand) |
| **Emergency Handling** | None (Wait for cycle) | **Instant** (Immediate Priority) |
| **Adaptability** | Zero | **High** (Reacts to density changes) |

### 6. Conclusion & Future Scope
The implemented system successfully demonstrates how AI can optimize traffic control. The adaptive algorithm significantly reduces theoretical wait times and improves flow efficiency.

### 7. Hardware & Deployment Specifications (Conceptual)
For a real-world implementation, the system would be deployed as follows:

**1. Sensor Type & Placement:**
- **Primary Sensors**: High-definition CCTV Cameras with Night Vision.
- **Placement**: Mounted on the header of the traffic signal mast arm or a separate pole 5-6 meters high, facing the oncoming traffic.
- **Field of View**: The cameras should cover each lane specifically.

**2. Sensing Zone (Distance):**
- **Coverage Area**: The "Region of Interest" (ROI) for the AI model typically starts from the **Stop Line** and extends **50 to 100 meters** upstream.
- **Counting Logic**: Vehicles are detected and counted as they enter this ROI. The density is calculated based on the number of vehicles occupying this 100m stretch.

**Future Scope**:
- Integration with real CCTV feeds using YOLOv8 for vehicle detection.
- Multi-intersection synchronization (Green Corridor).
- Mobile app for emergency services to trigger priority remotely.
