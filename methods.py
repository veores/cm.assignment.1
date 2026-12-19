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
