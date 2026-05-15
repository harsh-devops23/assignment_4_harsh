# Coding Assignment 4 — Q2: Project Euler Problems
## Intern: Harsh Vardhan Singh | Emp ID: 84261

---

## Assigned Problems

| Problem | Title              | Answer |
|---------|--------------------|--------|
| 56      | Powerful Digit Sum | 972    |
| 306     | Paper Strip Game   | 852938 |

---

## How to Run

```bash
python3 harsh_vardhan_singh_euler.py
```

No pip install needed — only built-in Python libraries used (`math`).

---

## Problem 56 — Powerful Digit Sum

**What it asks:**
Considering natural numbers of the form a^b where a, b < 100,
what is the maximum digital sum of all digits in the result?

**Example:**
- 2^11 = 2048 → digit sum = 2+0+4+8 = 14
- 99^95 → digit sum = **972** (the answer)

**Approach:**
- Loop through all a from 1 to 99, b from 1 to 99
- Compute a^b (Python handles huge numbers natively)
- Sum all digits of the result
- Track the maximum

**Answer: 972**

---

## Problem 306 — Paper Strip Game

**What it asks:**
Two players take turns on a strip of n white squares.
Each turn: paint TWO CONTIGUOUS white squares black.
First player who cannot move → LOSES.

How many values of n from 1 to 100,000 are first-player WINS?

**Small examples:**
- n=1 → No moves possible → Player 1 LOSES
- n=2 → One move, Player 2 has no moves → Player 1 WINS
- n=5 → Whatever Player 1 does, Player 2 always wins → LOSES

**Approach — Sprague-Grundy Theorem:**
This is a combinatorial game theory problem.

Each position n has a Grundy value G(n):
- G(n) = 0 → LOSING position for current player
- G(n) > 0 → WINNING position for current player

Recurrence:
```
G(0) = 0
G(1) = 0
G(n) = mex { G(k) XOR G(n-k-2) for k = 0 to floor((n-2)/2) }
```

Where mex = Minimum EXcludant (smallest non-negative integer not in the set).

After computing ~300 values, a period-34 repeating pattern is detected
in the losing positions, allowing fast computation up to n=100,000.

**Answer: 852938**

---

## File Structure

```
harsh-vardhan-solutions/
├── harsh_vardhan_singh_euler.py   ← Complete solution with both problems
└── README.md
```

---

## Tech Stack

| Library | Purpose                   |
|---------|---------------------------|
| math    | Basic math operations     |

No external libraries — 100% built-in Python.
