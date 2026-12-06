from task_2_trapezoidal_integration import trapezoidal_integration


def simpson_13(x, y, start, end):
    h = (x[end] - x[start]) / (end - start)
    total = y[start] + y[end]
    for i in range(start + 1, end):
        if (i - start) % 2 == 1:
            total = total + 4 * y[i]
        else:
            total = total + 2 * y[i]
    return h * total / 3


def simpson_38(x, y, start):
    h = (x[start + 3] - x[start]) / 3
    return 3 * h * (y[start] + 3 * y[start + 1] + 3 * y[start + 2] + y[start + 3]) / 8


def simpson_integration(x, y):
    n = len(x)
    if n != len(y):
        raise ValueError("x and y must have the same length")
    if n < 2:
        raise ValueError("At least 2 points are needed")
    intervals = n - 1
    if intervals == 1:
        return trapezoidal_integration(x, y)
    if intervals % 2 == 0:
        return simpson_13(x, y, 0, n - 1)
    if intervals == 3:
        return simpson_38(x, y, 0)
    return simpson_13(x, y, 0, n - 4) + simpson_38(x, y, n - 4)
