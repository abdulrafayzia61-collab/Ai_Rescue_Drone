# AI Disaster Rescue Drone

<table>
  <tr><th colspan="2">Project Leaders</th></tr>
  <tr><th>Name</th><th>Roll No.</th></tr>
  <tr><td>Abdul Rafay Zia</td><td>F23BARIN1E02091</td></tr>
  <tr><td>Uzair Younas</td><td>F23BARIN1E02056</td></tr>
  <tr><td colspan="2">&nbsp;</td></tr>
  <tr><th colspan="2">Participants</th></tr>
  <tr><th>Name</th><th>Roll No.</th></tr>
  <tr><td>Absham</td><td>F23BARIN1E0283</td></tr>
  <tr><td>Syed Zain</td><td>F23BARIN1E0287</td></tr>
  <tr><td>Hassan Nisar Rao</td><td>F23BARIN1E0297</td></tr>
</table>

An autonomous aerial search simulation for a damaged site. A quadrotor takes off, surveys the area, builds an occupancy map from virtual LiDAR, avoids buildings and heat zones, classifies aerial camera candidates with a trained neural network, records confirmed victim locations, returns to base and lands.

![Mission control preview](docs/mission_preview.png)

## Windows quick start

1. Clone the repository or download and extract the entire ZIP.
2. Open the project folder containing `setup_windows.bat`.
3. Install Python 3.10 or newer with Tk support if Python is not already installed.
4. Double-click `setup_windows.bat`. The first setup may need internet to install NumPy.
5. Double-click `run_demo.bat` for the interactive mission.

**Roman Urdu** — ZIP extract karein, phir `setup_windows.bat` chalayein. Setup ke baad `run_demo.bat` se 3D simulation khulegi. Mouse drag se scene ghoomta hai aur wheel se zoom hota hai. Drone victims ki location report karta hai aur base par wapas land karta hai.

## Run options

| File | Purpose |
|---|---|
| `run_demo.bat` | Interactive fixed scenario |
| `run_random.bat` | Interactive seeded variation |
| `run_headless.bat` | Run without a window |
| `run_sensor_test.bat` | Check virtual sensors and mapping |
| `run_tests.bat` | Run automated tests |

From a terminal in the project folder after setup

```powershell
.\.venv\Scripts\python.exe main.py --mode random --seed 8
.\.venv\Scripts\python.exe main.py --headless --mode demo
.\.venv\Scripts\python.exe main.py --sensor-test
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

On Linux or macOS, create a virtual environment with `python3 -m venv .venv`, install `requirements.txt` using its Python, and run `python main.py`. The GUI also needs Tkinter.

## Mission controls

Drag the scene to orbit. Scroll to zoom. Press **Space** to pause or resume, **R** to reset the view, and **Esc** to close. The bottom bar offers restart and 1×, 2×, 4× and 8× playback.

The right panel shows flight telemetry, the live synthetic nadir camera, the occupancy map and confirmed locations. Cyan lines show the planned path. Orange areas indicate simulated hazards. The scene displays animated rotors, a ground shadow, altitude, buildings and rubble.

## What is included

- Height-aware, kinematic quadrotor flight with bounded speed, acceleration, climb rate and yaw rate
- Procedural scene variations, buildings, low rubble and restricted heat zones
- Horizontal virtual LiDAR, an altitude-dependent aerial camera and a simulated hazard sensor
- Online log-odds mapping, obstacle inflation, A* planning and route replanning
- A trained NumPy MLP for synthetic aerial silhouette candidates, with bundled weights
- Repeated detection confirmation and estimated ground coordinates
- Takeoff, search, return, landing and mission-result JSON files
- Training, validation, tests, architecture notes and presentation material

## Scope

This is a **simulation prototype**. The camera is orthographic and uses synthetic magenta markers for candidate proposals. The classifier has only been evaluated on synthetic shapes. A located victim is a reported position, not a physical rescue. The flight model is kinematic and does not simulate rotor forces, wind, battery or real GPS. The simulator supplies ideal pose. Real deployment requires a validated perception system, flight hardware, safety engineering and appropriate operational approvals.

Results are written to `results/` after a mission finishes. See `docs/` for the system design, model details, measured validation and viva notes. Settings are in `config.json`.

## Validation

The included validation report records 21 successful simulated missions out of 21, with zero contacts and zero false confirmations in those runs. The scenarios are variations of one synthetic site. The automated suite contains eight tests. Run `python tools/validate.py` to regenerate the report using the project environment.

## Repository layout

| Path | Contents |
|---|---|
| `rescue_drone/` | Simulation, perception, navigation and dashboard |
| `assets/models/` | Trained model weights and training metrics |
| `docs/` | Preview, report, architecture, validation and presentation notes |
| `tests/` | Automated system tests |
| `tools/` | Model training, validation and preview generation |
| `results/` | Example mission output |
