def newton_raphson(f, df, x0, es=0.0001, imax=100):
    x = x0
    for i in range(imax):
        slope = df(x)
        if slope == 0:
            return None

        x_new = x - f(x) / slope

        if f(x_new) == 0:
            return x_new

        if x_new != 0:
            ea = (x_new - x) / x_new * 100
            if ea < 0:
                ea = -ea
            if ea < es:
                return x_new

        x = x_new

    return None
