import math
import methods
import csv
import cmath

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


# --- производные (вручную) для Ньютона ---
def df1(x):
    return 3 * x**2 - 14 * x + 20

def df2(x):
    return -math.exp(-x) - 5

def df3(x):
    return 3 * (x - 5) ** 2

def df4(x):
    return 1 / (1 + (x - 2) ** 2)

# --- комплексные версии f для метода Мюллера ---
def c1(x):
    return x**3 - 7 * x**2 + 20 * x - 24

def c2(x):
    return cmath.exp(-x) - 5 * x

def c3(x):
    return (x - 5) ** 3

def c4(x):
    return cmath.atan(x - 2)


# Все задачи и их параметры
problems = [
    {
        "name": "P1",
        "f": f1,
        "g": g1,
        "df": df1,
        "fc": c1,
        "a": 1.5,
        "b": 5,
        "x0": 4.2
    },
    {
        "name": "P2",
        "f": f2,
        "g": g2,
        "df": df2,
        "fc": c2,
        "a": 0,
        "b": 1,
        "x0": 0.5
    },
    {
        "name": "P3",
        "f": f3,
        "g": g3,
        "df": df3,
        "fc": c3,
        "a": 4,
        "b": 6.5,
        "x0": 6.5
    },
    {
        "name": "P4",
        "f": f4,
        "g": g4,
        "df": df4,
        "fc": c4,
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

        # Secant
        result = methods.secant(f, a, b)
        results.append({"problem": name, "method": "Secant", **result})

        # Newton-Raphson
        result = methods.newton(f, problem["df"], x0)
        results.append({"problem": name, "method": "Newton", **result})

        # Muller (a, (a+b)/2, b)
        result = methods.muller(problem["fc"], a, (a + b) / 2, b)
        results.append({"problem": name, "method": "Muller", **result})

    # Дополнительный запуск Мюллера для P1 (4, 5, 6)
    result = methods.muller(c1, 4, 5, 6)
    results.append({"problem": "P1", "method": "Muller (extra 4,5,6)", **result})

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
            writer.writerow({k: ("-" if v is None else v) for k, v in result.items()})

    print("Results successfully saved to results.csv")


if __name__ == "__main__":
    save_results()
