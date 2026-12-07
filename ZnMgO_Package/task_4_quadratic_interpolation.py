def quadratic_interpolation(x_nodes, y_nodes, x):
    first_01 = (y_nodes[1] - y_nodes[0]) / (x_nodes[1] - x_nodes[0])
    first_12 = (y_nodes[2] - y_nodes[1]) / (x_nodes[2] - x_nodes[1])
    second_012 = (first_12 - first_01) / (x_nodes[2] - x_nodes[0])

    b0 = y_nodes[0]
    b1 = first_01
    b2 = second_012
    value = b0 + b1 * (x - x_nodes[0])
    value = value + b2 * (x - x_nodes[0]) * (x - x_nodes[1])
    return value
