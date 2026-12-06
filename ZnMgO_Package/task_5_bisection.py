def bisection(f, xl, xu, es=0.0001, imax=100):
    if f(xl) == 0:
        return xl
    if f(xu) == 0:
        return xu
    if f(xl) * f(xu) > 0:
        return None

    xr = xl
    for i in range(imax):
        xr_old = xr
        xr = (xl + xu) / 2

        if f(xr) == 0:
            return xr

        if f(xl) * f(xr) < 0:
            xu = xr
        else:
            xl = xr

        if xr != 0:
            ea = (xr - xr_old) / xr * 100
            if ea < 0:
                ea = -ea
            if ea < es:
                return xr

    return xr
