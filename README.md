# 🟡 Pac‑Man — Python & Pygame

A fully‑playable Pac‑Man clone built in Python using Pygame.  
This project features multi‑level gameplay, ghost AI, difficulty modes, animations, sound effects, and a polished menu system — designed as a portfolio‑ready demonstration of game development fundamentals.

---

## 🎮 Features

- **Classic Pac‑Man gameplay**
- **Three levels** with unique layouts
- **Ghost AI** using BFS pathfinding
- **Scatter / Chase modes** like the original arcade game
- **Frightened mode** when Pac‑Man eats a power pellet
- **Difficulty selection** (Easy, Normal, Hard)
- **Main Menu** (Start / Quit)
- **Start Screen** with difficulty selection
- **Pause system**
- **Animated ghosts**
- **Sound effects** (chomp, power pellet, ghost eaten, death, win)
- **High score saving**
- **Win screen & Game Over screen**

---

## 🧠 Ghost AI

Each ghost has a unique personality:

- **Blinky** — chases Pac‑Man directly  
- **Pinky** — targets four tiles ahead of Pac‑Man  
- **Inky** — uses a vector between Pac‑Man and Blinky  
- **Clyde** — chases Pac‑Man unless too close  

Ghosts switch between **Scatter** and **Chase** modes on a timer, just like the original game.

Pathfinding uses **Breadth‑First Search (BFS)** to navigate the maze.

---

## 🗺️ Levels

The game includes **three levels**, each with:

- Different pellet layouts  
- Different ghost spawn positions  
- Different power pellet placements  

Completing all levels triggers a **Win Screen**.

---

## 🕹️ Controls

| Key | Action |
|-----|--------|
| ↑   | Move Up |
| ↓   | Move Down |
| ←   | Move Left |
| →   | Move Right |
| P   | Pause Game |
| 1/2/3 | Select Difficulty |

---

## 🔊 Sound Effects

The game supports optional sound effects:

- Pellet chomp  
- Power pellet  
- Ghost eaten  
- Pac‑Man death  
- Win jingle  

Place your `.wav` files in a folder named `sounds/`.

---

## 🚀 How to Run

1. Install Python 3  
2. Install Pygame:  
   ```bash
   pip install pygame
