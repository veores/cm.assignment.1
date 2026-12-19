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

print("P1:", methods.bisection(f1, 1.5, 5))
print("P2:", methods.bisection(f2, 0, 1))
print("P3:", methods.bisection(f3, 4, 6.5))
print("P4:", methods.bisection(f4, -2, 8))