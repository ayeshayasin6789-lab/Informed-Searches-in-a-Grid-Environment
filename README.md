# Dynamic Pathfinding Agent

## Overview
This project implements a grid-based pathfinding agent using **A\*** and
**Greedy Best-First Search (GBFS)**. The system provides an interactive
environment with real-time visualization of informed search algorithms.

## Features
- User-defined grid size
- Random obstacle generation with adjustable density
- Interactive map editor (mouse-based obstacle placement)
- A* and Greedy Best-First Search algorithms
- Manhattan and Euclidean heuristics (toggleable)
- Step-by-step visualization of:
  - Frontier nodes (Yellow)
  - Visited nodes (Blue)
  - Final path (Green)

## Controls
- **A** → Select A*
- **G** → Select Greedy Best-First Search
- **M** → Manhattan heuristic
- **E** → Euclidean heuristic
- **SPACE** → Start search
- **R** → Generate random maze
- **Mouse Click** → Add / remove obstacles
- **ESC** → Exit program

## Requirements
- Python 3.x
- Pygame

Install dependency:
```bash
pip install Pygame
How to Run
python dynamic_pathfinding.py