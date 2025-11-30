# Airline Planner Simulation Tool

A Python-based airline route planning and simulation tool with graph algorithms, scheduling logic, passenger flow modeling, and interactive GUI.

## Features

- **Route Optimization**: Dijkstra's algorithm for shortest path finding
- **Flight Scheduling**: Conflict detection and turnaround time constraints
- **Passenger Simulation**: Demand modeling and load factor calculation
- **Interactive GUI**: Network visualization with Tkinter and matplotlib

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Components

- **graph_engine.py**: Airport network graph with pathfinding algorithms
- **scheduler.py**: Flight scheduling with conflict detection
- **passenger_sim.py**: Passenger demand and revenue estimation
- **gui.py**: Interactive visualization interface

## Sample Network

Includes major US airports: JFK, LAX, ORD, DEN, ATL, MIA, SFO, SEA, BOS, LAS
