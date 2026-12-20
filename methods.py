import math
def inter_val_theor(fa, fb):
	return fa * fb < 0

def bisection(f, a, b, tol = 1e-9, max_iter = 200):
	fa = f(a)
	fb = f(b)
	if fa == 0:
		return {
			"root" : a,
			"iterations" : 0,
			"final_step" : None,
			"residual" : abs(fa),
			"status" : "converged"
		}

	if fb == 0:
		return {
			"root" : b,
			"iterations" : 0,
			"final_step" : None,
			"residual" : abs(fb),
			"status" : "converged"
		}

	if not inter_val_theor(fa, fb):
		return {
			"root" : None,
			"iterations" : 0,
			"final_step" : None,
			"residual" : None,
			"status" : "no_bracket"
		}

	prev_c = None
	final_step = None

	for i in range(1, max_iter + 1):
		c = (a + b) / 2
		fc = f(c)

		if not math.isfinite(c) or abs(c) > 1e12 or not math.isfinite(fc):
			return {
    		    "root": c,
    		    "iterations": i,
    		    "final_step": final_step,
    		    "residual": None,
    		    "status": "diverged"
    		}

		if fc == 0:
			return {
				"root" : c,
				"iterations" : i,
				"final_step" : final_step,
				"residual" : abs(fc),
				"status" : "converged"
			}

		if prev_c is not None:
			final_step = abs(c - prev_c)

			if final_step < tol:
				return {
					"root" : c,
					"iterations" : i,
					"final_step" : final_step,
					"residual" : abs(fc),
					"status" : "converged"
				}
		prev_c = c

		if inter_val_theor(fa, fc):
			b = c
			fb = fc
		else:
			a = c
			fa = fc

	return {
		"root" : c,
		"iterations" : max_iter,
		"final_step" : final_step,
		"residual" : abs(f(c)),
		"status" : "max_iter"
	}

def fixedPoint(g, f, x0, tol = 1e-9, max_iter = 200):
	x_prev = x0
	final_step = None;
	for i in range(1, max_iter + 1):
		x_cur = g(x_prev)
		if not math.isfinite(x_cur) or abs(x_cur) > 1e12:
			return {
				"root": x_cur,
				"iterations": i,
				"final_step": final_step,
				"residual": None,
				"status": "diverged"
			}
		final_step = abs(x_cur - x_prev)
		
		if(abs(x_cur - x_prev) < tol):
			return {
				"root": x_cur,
				"iterations": i,
				"final_step": final_step,
				"residual": abs(f(x_cur)),
				"status": "converged"
			}


		x_prev = x_cur

	return {
		"root": x_cur,
		"iterations": max_iter,
		"final_step": final_step,
		"residual": abs(f(x_cur)),
		"status": "max_iter"
	}
		


def falsePosition(f, a, b, tol=1e-9, max_iter=200):
    fa = f(a)
    fb = f(b)
    final_step = None

    if fa == 0:
        return {
            "root": a,
            "iterations": 0,
            "final_step": None,
            "residual": abs(fa),
            "status": "converged"
        }

    if fb == 0:
        return {
            "root": b,
            "iterations": 0,
            "final_step": None,
            "residual": abs(fb),
            "status": "converged"
        }

    if not inter_val_theor(fa, fb):
        return {
            "root": None,
            "iterations": 0,
            "final_step": None,
            "residual": None,
            "status": "no_bracket"
        }

    x_prev = None

    for i in range(1, max_iter + 1):
        denominator = fb - fa

        if denominator == 0:
            return {
                "root": None,
                "iterations": i - 1,
                "final_step": final_step,
                "residual": None,
                "status": "failed"
            }

        x_cur = (a * fb - b * fa) / denominator
        fx = f(x_cur)

        if not math.isfinite(x_cur) or abs(x_cur) > 1e12 or not math.isfinite(fx):
            return {
                "root": x_cur,
                "iterations": i,
                "final_step": final_step,
                "residual": None,
                "status": "diverged"
            }

        if fx == 0:
            return {
                "root": x_cur,
                "iterations": i,
                "final_step": final_step,
                "residual": 0,
                "status": "converged"
            }

        if x_prev is not None:
            final_step = abs(x_cur - x_prev)

            if final_step < tol:
                return {
                    "root": x_cur,
                    "iterations": i,
                    "final_step": final_step,
                    "residual": abs(fx),
                    "status": "converged"
                }

        if inter_val_theor(fa, fx):
            b = x_cur
            fb = fx
        else:
            a = x_cur
            fa = fx

        x_prev = x_cur

    return {
        "root": x_cur,
        "iterations": max_iter,
        "final_step": final_step,
        "residual": abs(fx),
        "status": "max_iter"
    }


# ===================== Secant, Newton-Raphson, Muller =====================
import cmath


def _res(x, n, step, f, status):
    try:
        residual = abs(f(x))
    except Exception:
        residual = None
    return {"root": x, "iterations": n, "final_step": step,
            "residual": residual, "status": status}


def _bad(x):
    return (not cmath.isfinite(x)) or abs(x) > 1e12


def secant(f, x_prev, x, tol=1e-9, max_iter=200):
    n, step = 0, None
    try:
        while n < max_iter:
            fp, fc = f(x_prev), f(x)
            if fc == 0:
                return _res(x, n, step, f, "converged")
            if fc == fp:  # division by zero
                return _res(x, n, step, f, "failed")
            x_new = x - fc * (x - x_prev) / (fc - fp)
            n += 1
            step = abs(x_new - x)
            x_prev, x = x, x_new
            if _bad(x):
                return _res(x, n, step, f, "diverged")
            if f(x) == 0 or step < tol:
                return _res(x, n, step, f, "converged")
    except (OverflowError, ValueError):
        return _res(x, n, step, f, "diverged")
    return _res(x, n, step, f, "max_iter")


def newton(f, df, x, tol=1e-9, max_iter=200):
    n, step = 0, None
    try:
        while n < max_iter:
            fx = f(x)
            if fx == 0:
                return _res(x, n, step, f, "converged")
            dfx = df(x)
            if dfx == 0:  # division by zero
                return _res(x, n, step, f, "failed")
            x_new = x - fx / dfx
            n += 1
            step = abs(x_new - x)
            x = x_new
            if _bad(x):
                return _res(x, n, step, f, "diverged")
            if f(x) == 0 or step < tol:
                return _res(x, n, step, f, "converged")
    except (OverflowError, ValueError):
        return _res(x, n, step, f, "diverged")
    return _res(x, n, step, f, "max_iter")


def muller(f, p0, p1, p2, tol=1e-9, max_iter=200):
    """f must accept complex numbers (use cmath inside)."""
    x0, x1, x2 = complex(p0), complex(p1), complex(p2)
    n, step = 0, None
    try:
        while n < max_iter:
            f0, f1, f2 = f(x0), f(x1), f(x2)
            if f2 == 0:
                return _res(x2, n, step, f, "converged")
            h1, h2 = x1 - x0, x2 - x1
            if h1 == 0 or h2 == 0 or h1 + h2 == 0:
                return _res(x2, n, step, f, "failed")
            d1, d2 = (f1 - f0) / h1, (f2 - f1) / h2
            a = (d2 - d1) / (h1 + h2)
            b = a * h2 + d2
            c = f2
            disc = cmath.sqrt(b * b - 4 * a * c)
            den = b + disc if abs(b + disc) > abs(b - disc) else b - disc
            if den == 0:  # division by zero
                return _res(x2, n, step, f, "failed")
            x3 = x2 - 2 * c / den
            n += 1
            step = abs(x3 - x2)
            x0, x1, x2 = x1, x2, x3
            if _bad(x2):
                return _res(x2, n, step, f, "diverged")
            if f(x2) == 0 or step < tol:
                return _res(x2, n, step, f, "converged")
    except (OverflowError, ValueError, ZeroDivisionError):
        return _res(x2, n, step, f, "diverged")
    return _res(x2, n, step, f, "max_iter")
