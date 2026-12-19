import math
import methods
import csv

def f1(x):
	return math.pow(x, 3) - 7 * math.pow(x, 2) + 20 * x - 24

def f2(x):
	return math.exp(-x) - 5 * x

def f3(x):
	return math.pow(x - 5, 3)

def f4(x):
	return math.atan(x - 2)

def g1(x):
    return x - f1(x) / 5

def g2(x):
    return math.exp(-x) / 5

def g3(x):
    return x - f3(x)

def g4(x):
    return x - f4(x)


# Все задачи и их параметры
problems = [
    {
        "name": "P1",
        "f": f1,
        "g": g1,
        "a": 1.5,
        "b": 5,
        "x0": 4.2
    },
    {
        "name": "P2",
        "f": f2,
        "g": g2,
        "a": 0,
        "b": 1,
        "x0": 0.5
    },
    {
        "name": "P3",
        "f": f3,
        "g": g3,
        "a": 4,
        "b": 6.5,
        "x0": 6.5
    },
    {
        "name": "P4",
        "f": f4,
        "g": g4,
        "a": -2,
        "b": 8,
        "x0": 0
    }
]


def save_results():
    results = []

    for problem in problems:
        f = problem["f"]
        g = problem["g"]
        a = problem["a"]
        b = problem["b"]
        x0 = problem["x0"]
        name = problem["name"]

        # Bisection
        result = methods.bisection(f, a, b)
        results.append({
            "problem": name,
            "method": "Bisection",
            **result
        })

        # False Position
        result = methods.falsePosition(f, a, b)
        results.append({
            "problem": name,
            "method": "False Position",
            **result
        })

        # Fixed Point
        result = methods.fixedPoint(g, f, x0)
        results.append({
            "problem": name,
            "method": "Fixed Point",
            **result
        })

    # Запись результатов в CSV
    with open("results.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "problem",
            "method",
            "root",
            "iterations",
            "final_step",
            "residual",
            "status"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for result in results:
            writer.writerow(result)

    print("Results successfully saved to results.csv")


save_results()
