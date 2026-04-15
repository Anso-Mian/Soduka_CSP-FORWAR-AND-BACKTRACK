# 🤖 AI Pathfinder — Search Algorithm Visualizer

> An interactive grid-based pathfinding visualizer built in Python, demonstrating classic AI search algorithms with step-by-step animations.

**Created by:** Ans Rizwan & Muhammad Shaheer
**Course:** Artificial Intelligence — Assignment #01
**IDs:** 24F-0779 , 24F-0785  

---

## 📸 Preview

```
┌─────────────────────────────────────┐
│   AI PATH VISUALIZER — BFS          │
│                                     │
│  S · · · · ║ · · · ·                │
│  · · · · · ║ · · · ·                │
│  · · · · · ║ · · T ·                │
│  · · · · · ║ · · · ·                │
│  · · · · · ║ · · · ·                │
│                                     │
│  🟨 Explored  🟠 Frontier  🟩 Path  │
└─────────────────────────────────────┘
```

---

## ✨ Features

| Algorithm | Description |
|-----------|-------------|
| **BFS** | Breadth-First Search — explores level by level, guarantees shortest path |
| **DFS** | Depth-First Search — dives deep along one path before backtracking |
| **UCS** | Uniform Cost Search — finds lowest-cost path using a priority queue |
| **DLS** | Depth-Limited Search — DFS with a configurable depth cap |
| **IDDFS** | Iterative Deepening DFS — combines BFS optimality with DFS memory efficiency |
| **Bidirectional** | Searches from both start and target simultaneously until they meet |

- 🗺️ 10×10 animated grid with wall obstacles
- 🎨 Color-coded visualization: explored (yellow), frontier (orange), final path (green)
- ▶️ Step-by-step animation with `matplotlib`
- 🔢 Interactive menu to select any algorithm at runtime

---

## 🛠️ Installation

### Prerequisites

- Python 3.8+
- pip

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-pathfinder.git
cd ai-pathfinder
```

### 2. Install dependencies

```bash
pip install matplotlib numpy
```

> That's it! No other packages needed.

---

## ▶️ How to Run

```bash
python pathfinder.py
```

You will see an interactive menu in the terminal:

```
AI Pathfinder Menu

1. BFS  2. DFS  3. UCS  4. DLS  5. IDDFS  6. Bidirectional  7. Exit

Select Algorithm: _
```

- Type a number (1–6) and press **Enter** to run that algorithm
- A window will pop up showing the animated grid
- Close the window to return to the menu
- Type **7** to exit

> **DLS (option 4)** will also ask you to enter a depth limit before running.

---

## 🗺️ Grid Setup

The grid is a **10×10** map configured in `AIPathfinder.__init__()`:

| Setting | Value |
|---------|-------|
| Grid Size | 10 × 10 |
| Start Position | `(7, 7)` — marked **S** in green |
| Target Position | `(8, 1)` — marked **T** in blue |
| Wall / Obstacle | Column 5, rows 2–7 (marked in dark color) |

You can customize these values directly in the `__init__` method:

```python
self.start = (7, 7)       # Change start position (row, col)
self.target = (8, 1)      # Change target position (row, col)
self.grid[2:8, 5] = -1    # Change wall location
```

---

## 📁 Project Structure

```
ai-pathfinder/
│
├── pathfinder.py   # Main source file (all algorithms + visualizer)
└── README.md            # This file
```

---

## 🧠 How Each Algorithm Works

<details>
<summary><b>BFS — Breadth-First Search</b></summary>

Uses a **queue (FIFO)**. Expands all nodes at the current distance before moving deeper. Guarantees the **shortest path** in terms of number of moves.

```
Start → explore all neighbors → explore their neighbors → ...
```
</details>

<details>
<summary><b>DFS — Depth-First Search</b></summary>

Uses a **stack (LIFO)**. Goes as deep as possible along one branch before backtracking. Does **not** guarantee the shortest path but uses less memory.

```
Start → go deep → hit dead end → backtrack → try another path
```
</details>

<details>
<summary><b>UCS — Uniform Cost Search</b></summary>

Uses a **priority queue**. Always expands the node with the **lowest accumulated cost**. Since all moves cost 1 here, it behaves like BFS but generalizes to weighted graphs.
</details>

<details>
<summary><b>DLS — Depth-Limited Search</b></summary>

Same as DFS, but stops exploring any path deeper than the specified **depth limit**. Useful when you know roughly how far the target is.
</details>

<details>
<summary><b>IDDFS — Iterative Deepening DFS</b></summary>

Runs DLS repeatedly, increasing the depth limit by 1 each time (0, 1, 2, 3...). Combines the **space efficiency of DFS** with the **completeness of BFS**.
</details>

<details>
<summary><b>Bidirectional Search</b></summary>

Runs **two simultaneous searches** — one from the start forward, one from the target backward — and stops when they meet in the middle. Can be significantly faster than one-directional search.
</details>

---

## 📦 Dependencies

| Package | Purpose | Install |
|---------|---------|---------|
| `matplotlib` | Grid visualization & animation | `pip install matplotlib` |
| `numpy` | Grid array creation | `pip install numpy` |
| `collections` | Queue & deque for BFS/Bidirectional | Built-in |
| `heapq` | Priority queue for UCS | Built-in |

---

## 💡 Recommended Commit History

For assignment submission, your commits should look something like this:

```
git commit -m "Initial project structure and grid setup"
git commit -m "Add BFS implementation with visualization"
git commit -m "Add DFS and DLS with depth limit support"
git commit -m "Add UCS with priority queue"
git commit -m "Add IDDFS algorithm"
git commit -m "Add Bidirectional search"
git commit -m "Fix target tuple bug and keyword argument errors"
git commit -m "Polish visualizer and add README"
```

---

## 👥 Authors

| Name | ID |
|------|----|
| Ans Rizwan | 24F-0779 |
| Muhammad Shaheer | 24F-0785 |

---

## 📄 License

This project was created for educational purposes as part of an Artificial Intelligence course assignment.