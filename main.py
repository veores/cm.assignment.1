import math
import methods

def f1(x):
	return math.pow(x, 3) - 7 * math.pow(x, 2) + 20 * x - 24

def f2(x):
	return math.exp(-x) - 5 * x

def f3(x):
	return math.pow(x - 5, 3)

def f4(x):
	return math.atan(x - 2)

print("P1 Bisection: ", methods.bisection(f1, 1.5, 5))
print("P2 Bisection: ", methods.bisection(f2, 0, 1))
print("P3 Bisection: ", methods.bisection(f3, 4, 6.5))
print("P4 Bisection: ", methods.bisection(f4, -2, 8))

print("P1 False Position: ", methods.falsePosition(f1, 1.5, 5))
print("P2 False Position: ", methods.falsePosition(f2, 0, 1))
print("P3 False Position: ", methods.falsePosition(f3, 4, 6.5))
print("P4 False Position: ", methods.falsePosition(f4, -2, 8))

def g1(x):
    return x - f1(x) / 5

def g2(x):
    return math.exp(-x) / 5

def g3(x):
    return x - f3(x)

def g4(x):
    return x - f4(x)

print("P1 Fixed Point: ", methods.fixedPoint(g1, f1, 4.2))
print("P2 Fixed Point: ", methods.fixedPoint(g2, f2, 0.5))
print("P3 Fixed Point: ", methods.fixedPoint(g3, f3, 6.5))
print("P4 Fixed Point: ", methods.fixedPoint(g4, f4, 0))
