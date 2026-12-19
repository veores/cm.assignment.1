def inter_val_theor(fa, fb):
	if(fa * fb < 0):
		return True
	return False

def bisection(f, a, b, tol = 1e-9, maxIter = 200):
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

	for i in range(1, maxIter + 1):
		c = (a + b) / 2
		fc = f(c)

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
		"iterations" : maxIter,
		"final_step" : final_step,
		"residual" : abs(f(c)),
		"status" : "max_iter"
	}

def fixedPoint():
	pass

def falsePosition():
	pass