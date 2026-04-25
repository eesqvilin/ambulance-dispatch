# Ambulance Dispatch System

## Project Overview

**Goal:** A Python-based ambulance dispatch system that uses pathfinding algorithms to find the fastest route while prioritizing life-threatening calls.

### Prototype 1
Implements Dijkstra’s Algorithm for on-demand pathfinding.

### Prototype 2
Implements Floyd-Warshall Algorithm for pre-calculated all-pairs shortest paths.

## How to Run

### Dependencies
Ensure pandas is installed:
```bash
pip install pandas
```

### Data
Ensure the `data/` folder contains all four CSV files:
*   `calls.csv`
*   `ambulance.csv`
*   `call_priority.csv`
*   `location_network.csv`

### Execution
Run the main script:
```bash
python main.py
```

### Output
*   Check the console for the **Total Algorithm Time**.
*   The `ambulance_call_log.csv` file is stored in the root directory of the project due to local development instead of `/var/log/ambulance_call_log.csv`.
