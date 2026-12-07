from task_2_trapezoidal_integration import trapezoidal_integration
from task_2_simpson_13 import simpson_13
from task_2_simpson_38 import simpson_38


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
