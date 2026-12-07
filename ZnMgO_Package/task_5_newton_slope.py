from task_5_linear_slope import linear_slope
from task_5_quadratic_slope import quadratic_slope
from task_5_cubic_slope import cubic_slope


def newton_slope(x_nodes, y_nodes, x):
    number_of_nodes = len(x_nodes)
    if number_of_nodes == 2:
        return linear_slope(x_nodes, y_nodes, x)
    if number_of_nodes == 3:
        return quadratic_slope(x_nodes, y_nodes, x)
    if number_of_nodes == 4:
        return cubic_slope(x_nodes, y_nodes, x)
    return None
