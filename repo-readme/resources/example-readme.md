<!-- A finished README in the default layout, from https://github.com/Pratyushm982/openmanipulator-x-digital-twin (shortened).
     Image and file paths belong to that repository. -->

<h1 align="center">OPEN-X Control</h1>

<h4 align="center">A physics-based digital twin and control suite for the <a href="https://emanual.robotis.com/docs/en/platform/openmanipulator_x/overview/">ROBOTIS OpenManipulator-X</a>, built on <a href="https://mujoco.org">MuJoCo</a>.</h4>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.12%2B-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/MuJoCo-3.x-orange.svg" alt="MuJoCo">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License"></a>
</p>

<p align="center">
  <a href="#summary">Summary</a> •
  <a href="#key-features">Key Features</a> •
  <a href="#how-to-use">How To Use</a> •
  <a href="#project-structure">Project Structure</a> •
  <a href="#documentation">Documentation</a> •
  <a href="#credits">Credits</a> •
  <a href="#license">License</a>
</p>

<p align="center">
  <img src="docs/images/dual_handover.png" alt="Dual-arm handover" width="49%">
  <img src="docs/images/panel_demos.png" alt="Control panel" width="49%">
</p>

## Summary

OPEN-X Control lets you program and demonstrate an OpenManipulator-X arm without risking the real one.
A MuJoCo simulation, a control panel and a motor layer share one controller, so what works in the
simulation is the same code that drives the hardware.

## Key Features

* **Physics-based digital twin** — objects are held by finger friction, not glued to the gripper.
* **One-click pick and place** — collision-checked before the arm moves.
* **Dual-arm cooperation** — relay, mid-air handover and parallel jobs.
* **Full control panel** — sliders, keyboard jog, Cartesian targets, teach and replay.
* **Real hardware ready** — DYNAMIXEL link with a mock motor bus for trying it without an arm.

## How To Use

You'll need [Git](https://git-scm.com) and [Python 3.12+](https://www.python.org/downloads/).

```bash
git clone https://github.com/Pratyushm982/openmanipulator-x-digital-twin.git
cd openmanipulator-x-digital-twin
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
python -m our_project.main
```

## Project Structure

```
openmanipulator-x-digital-twin/
├── our_project/
│   ├── main.py        # entry point
│   ├── core/          # kinematics, motion, tasks
│   ├── backends/      # simulation and motor drivers
│   ├── gui/           # control panel
│   ├── assets/        # robot model and scenes
│   └── config/        # joints, limits, motor settings
├── tests/
└── docs/
```

## Documentation

* **[User and Developer Guide](docs/GUIDE.md)** — panel, demos, hardware setup, configuration.

## Credits

- [openmanipulator-mujoco-sim](https://github.com/Flux-15/openmanipulator-mujoco-sim) — the robot model and meshes started from it
- [openmanipulator-x-full-control](https://github.com/Vedant28082005/openmanipulator-x-full-control) (MIT) — the motor link design is adapted from it

## License

MIT — see [LICENSE](LICENSE).
