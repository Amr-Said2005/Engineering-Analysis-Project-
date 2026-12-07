def simpson_38(x, y, start):
    h = (x[start + 3] - x[start]) / 3
    return 3 * h * (y[start] + 3 * y[start + 1] + 3 * y[start + 2] + y[start + 3]) / 8
