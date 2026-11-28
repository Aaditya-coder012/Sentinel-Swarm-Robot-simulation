# 🛰️ SentinelSwarm: Autonomous Robot Surveillance System

**SentinelSwarm** is a multi-agent autonomous surveillance simulation application. It models a decentralized fleet of autonomous sentinel robots patrolling dynamic spatial sectors, communicating peer-to-peer, detecting unauthorized intruders in real-time, and coordinating swarm-level threat responses.

---

## 📋 Table of Contents
- [Overview](#-overview)
- [System Architecture & What We Are Doing](#-system-architecture--what-we-are-doing)
- [How It Works](#-how-it-works)
- [Tech Stack & Why We Used Them](#-tech-stack--why-we-used-them)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Configuration & Controls](#-configuration--controls)

---

## 🔍 Overview

Autonomous multi-robot coverage is a critical domain in defense, search-and-rescue, and automated facility security. Instead of depending on a single central camera or human guard, **SentinelSwarm** simulates an autonomous swarm:
- **Spatial Grid Partitioning:** Automatically divides the arena into optimal non-overlapping patrol sectors.
- **Autonomous Navigation & Flocking:** Each sentinel autonomously patrols its assigned sector while utilizing soft collision-avoidance forces to avoid bumping into peer robots.
- **Dynamic Intrusion & Detection:** Intruders traverse the perimeter; when an intruder enters a sentinel's sensor envelope, an alert is triggered.
- **Audio Security Alarm:** An alarming two-tone tactical frequency beep (`winsound.Beep`) sounds instantly when any intruder is spotted, warning the operator.
- **Swarm Communication & Telemetry:** Sentinels broadcast immediate detection waves across the network, updating the swarm state and logging actionable telemetry to the central command feed without interruptive UI modals.

---

## ⚙️ System Architecture & What We Are Doing

```
┌─────────────────────────────────────────────────────────────┐
│                    SentinelSwarm GUI                        │
│   (CustomTkinter Cyberpunk Dark Tactical Interface)         │
├───────────────┬─────────────────────────────┬───────────────┤
│ Control Panel │     Simulation Canvas       │ Telemetry     │
│  - Sentinels  │  - Sector Grid overlay      │  - Live logs  │
│  - Velocities │  - Sentinels & Radars       │  - Severity   │
│  - Intrusion  │  - Target locks & Beacons   │  - Timestamps │
│  - Switches   │  - Neural Comms links       │  - Clean feed │
└───────┬───────┴──────────────┬──────────────┴───────┬───────┘
        │                      │                      │
        ▼                      ▼                      ▼
┌─────────────────────────────────────────────────────────────┐
│                     Simulation Core                         │
│  - World State: Zones, Robots, Intruders, Comms FX          │
│  - Physics Engine: Vector motion, Bounds, Collision Avoidance│
│  - Alert Manager: Peer broadcast & Threat neutralization    │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 How It Works

1. **Sector Allocation (`simulation/zone_manager.py`)**:
   - Given $N$ robots and an arena of dimensions $W \times H$, the area is divided into a grid matrix ($cols \times rows$). Each sentinel is granted custody of its dedicated sector.
2. **Autonomous Patrol & Steering (`simulation/movement.py` & `collision.py`)**:
   - Sentinels select random waypoints within their assigned bounds.
   - When multiple sentinels come close to each other, a repulsion force vector is applied to steer them away smoothly, preventing collisions.
3. **Detection & Threat Broadcast (`simulation/simulation_engine.py` & `communication/alert_manager.py`)**:
   - Every tick, the engine checks distance between sentinels and active intruders: $\sqrt{(x_r - x_i)^2 + (y_r - y_i)^2} \le r_{sensor}$.
   - Once locked on:
     - The detecting robot enters an `ALERT` state (visual pulsing crimson beacon).
     - A neural communication wavefront is rendered linking peer sentinels.
     - Peer sentinels acknowledge the alert and enter `RECEIVED` vigilance state.
     - Intruder coordinates, sector ID, and timestamp are published instantly into the **Telemetry & Alerts** sidebar feed.
     - After 10 seconds of tracking, the intruder is marked neutralized and safely purged from the arena.

---

## 🛠️ Tech Stack & Why We Used Them

| Technology | Purpose | Why We Used It |
|---|---|---|
| **Python 3** | Core Runtime | Cross-platform, rapid math/vector operations, clean object-oriented architecture. |
| **CustomTkinter** | Primary UI Framework | Modern dark-mode styling on top of Tkinter with high DPI scaling, rounded cards, and responsive widgets. |
| **Winsound & Audio Engine** | Sound Effects & Alarm | Zero-latency, native Windows security frequency generator running asynchronously on worker threads. |
| **Tkinter Canvas** | 60 FPS Tactical Grid Renderer | High-performance 2D hardware-accelerated drawing for geometry primitives, animated radar rings, heading vectors, coordinate grids, and particle pulses. |
| **Math & Vector Physics** | Engine Mechanics | Lightweight custom geometry and collision-avoidance without bulky external game engine dependencies. |
| **Event-Driven Architecture** | Communication | Loose coupling between the simulation engine, alert manager, and GUI panels. |

---

## 📁 Project Structure

```
SentinelSwarm/
├── main.py                          # Application entry point
├── requirements.txt                 # Dependencies (customtkinter)
├── README.md                        # Documentation & architecture guide
├── communication/
│   ├── __init__.py
│   └── alert_manager.py             # Broadcasts alarms & coordinates peer acknowledgments
├── simulation/
│   ├── __init__.py
│   ├── collision.py                 # Multi-agent distance checks & repulsion forces
│   ├── intruder.py                  # Intruder agent with random-walk kinematics
│   ├── movement.py                  # Sentinel waypoint picking & steering calculation
│   ├── robot.py                     # Sentinel state, sensor range, heading, & breadcrumbs
│   ├── simulation_engine.py         # Main physical loop (ticks, detections, lifetimes)
│   ├── world.py                     # Grid container for zones, sentinels, and threats
│   └── zone_manager.py              # Mathematical sector division algorithm
├── ui/
│   ├── __init__.py
│   ├── alert_popup.py               # (Archived/Optional) popup dialog
│   ├── control_panel.py             # Sliders, parameters, deployment, & switches
│   ├── main_window.py               # Root CTk window & HUD status integration
│   ├── simulation_canvas.py         # Tactical radar, neon graphics, & visual FX
│   └── updates_panel.py             # Real-time telemetry log with severity tags
└── utils/
    ├── __init__.py
    └── geometry.py                  # Distance, clamping, and rectangular boundary checks
```

---

## 💻 Getting Started

### 1. Requirements
Ensure Python 3.10+ is installed on your system.

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Launching the Application
Execute `main.py` using your Python interpreter:

```bash
# In Windows PowerShell:
python main.py

# Or if you have multiple Python versions installed:
& "C:\Users\DELL\AppData\Local\Programs\Python\Python314\python.exe" main.py
```

---

## 🎛️ Configuration & Controls

- **Fleet Configuration**:
  - `Patrol Sentinels`: Total robots deployed in the swarm (1–40).
  - `Min / Max Speed`: Range of autonomous patrol velocities in m/s.
  - `Sensor Range`: Radar detection radius in pixels.
- **Intrusion Testing**:
  - `Inject Single Intruder`: Spawns a moving target inside a random sector.
  - `Deploy Intrusion Wave`: Spawns multiple concurrent targets to stress-test swarm detection coverage.
- **Toggles**:
  - `Motion Trails`: Enable/disable path history breadcrumbs behind sentinels.
  - `Radar Range`: Show or hide scanner circles and heading radar rays.
