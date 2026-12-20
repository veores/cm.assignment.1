# Assignment 1 — Finding Roots Numerically

**Team:** T3 · **Problem Set:** E  
**Members:** Zharylgasyn Bekarys, Yerzhanov Amanzhol

---

## Project Structure

| File | Description |
| :--- | :--- |
| `methods.py` | Custom implementations of 6 root-finding methods: **Bisection**, **False Position**, **Fixed-Point**, **Secant**, **Newton**, and **Muller** (supports complex numbers). |
| `main.py` | Defines Set E problems (**P1–P4**), runs all **25 experiments** (6 methods × 4 problems + extra P1 Muller with start `4, 5, 6`), and exports output to `results.csv`. |
| `results.csv` | Generated results table from all experiments. |
| `T3_Set_E_Report (1).pdf` | Full written report for the assignment. |

---

## How to Run

No external packages required — only the Python standard library (`math`, `cmath`, `csv`). No built-in root solvers are used.

```bash
python main.py
