def linear_interpolation(x_nodes, y_nodes, x):
    b0 = y_nodes[0]
    b1 = (y_nodes[1] - y_nodes[0]) / (x_nodes[1] - x_nodes[0])
    return b0 + b1 * (x - x_nodes[0])
