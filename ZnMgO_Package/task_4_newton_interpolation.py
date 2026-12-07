from task_4_linear_interpolation import linear_interpolation
from task_4_quadratic_interpolation import quadratic_interpolation
from task_4_cubic_interpolation import cubic_interpolation


def newton_interpolation(x_nodes, y_nodes, x):
    number_of_nodes = len(x_nodes)
    if number_of_nodes == 2:
        return linear_interpolation(x_nodes, y_nodes, x)
    if number_of_nodes == 3:
        return quadratic_interpolation(x_nodes, y_nodes, x)
    if number_of_nodes == 4:
        return cubic_interpolation(x_nodes, y_nodes, x)
    return None
