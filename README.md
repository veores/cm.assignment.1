Assignment 1 - Finding Roots Numerically

Team T3, Problem Set E (Computational Mathematics)

Members: Zharylgasyn Bekarys, Yerzhanov Amanzhol

Files
methods.py - own implementations of the six methods: bisection, falsePosition, fixedPoint, secant, newton, muller (Muller works with complex numbers).
main.py - Set E problems P1-P4 (equations, derivatives, g(x), intervals, starting values), runs all 25 experiments (6 methods x 4 problems + extra P1 Muller with start 4, 5, 6) and writes results.csv.
results.csv - generated output.
Run
python main.py

Only the standard library is needed (math, cmath, csv). No library root solvers are used.

Set E data
Problem	f(x)	[a, b]	x0	other
P1	x^3 - 7x^2 + 20x - 24	[1.5, 5]	4.2	g(x) = x - f(x)/5
P2	e^(-x) - 5x	[0, 1]	0.5	g(x) = e^(-x)/5
P3	(x - 5)^3	[4, 6.5]	6.5	g(x) = x - f(x)
P4	arctan(x - 2)	[-2, 8]	0	g(x) = x - f(x)

Muller starts from a, (a+b)/2, b; secant from a, b. Extra Muller start for P1: (4, 5, 6).

Rules implemented
Each new approximation counts once; starting values do not count.
Stop at an exact zero or when |x_n - x_(n-1)| < 1e-9 (bracketing methods compare successive trial points from the second trial); at most 200 updates.
Status: converged, max_iter, diverged (non-finite iterate or |x_n| > 1e12), failed (division by zero), no_bracket (bracketing methods; an endpoint root is accepted first).
results.csv columns

problem, method, root, iterations, final_step, residual, status (- means the value is unavailable).
