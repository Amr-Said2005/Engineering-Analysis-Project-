def trapezoidal_integration(x, y):
    n = len(x)
    if n != len(y):
        raise ValueError("x and y must have the same length")
    if n < 2:
        raise ValueError("At least 2 points are needed")
    area = 0.0
    for i in range(n - 1):
        h = x[i + 1] - x[i]
        area = area + h * (y[i] + y[i + 1]) / 2
    return area
