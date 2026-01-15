# 🌌 Advanced Gravity Simulation (Python + Pygame)

A high-precision **2D N-body gravitational simulation** written in
Python using **Pygame**. The project models a Sun and multiple planets
interacting through Newtonian gravity with **energy-stable
integration**, orbit trails, camera controls, and time scaling.

---

## ✨ Features

- True **N-Body Gravity**
- Velocity Verlet Integration (high precision)
- Orbit Trails
- Zoom & Pan Camera
- Time Scale Control
- Softened Gravity for numerical stability
- Clean, modular architecture

---

## 📁 Project Structure

    gravity_sim/
    │── main.py
    │── body.py
    │── physics.py
    │── settings.py
    │── README.md

---

## 🧠 Physics Model

Newton's law of gravitation (scaled):

a = G \* Σ (m \* r) / (r² + ε²)\^(3/2)

Where: - G is the gravitational constant - ε is a softening factor - r
is the distance vector between bodies

Velocity Verlet integration is used for stability and energy
conservation.

---

## 🎮 Controls

Camera: - Mouse Wheel → Zoom - W / A / S / D → Pan

Time: - ↑ Arrow → Increase speed - ↓ Arrow → Decrease speed

---

## 🖥 Requirements

- Python 3.9+
- pygame

Install:

    pip install pygame

---

## ▶️ Run

    python main.py

---

## ⚙️ Configuration

Edit `settings.py` to change: - Gravity strength - Time step - Softening
factor - Screen size

---

## 🚀 Extensions

- Barnes--Hut optimization
- Collisions & merging
- Real solar system scaling
- Energy visualization

---

## 📜 License

MIT License

---

## ✍️ Author

Ahmed Sayed
