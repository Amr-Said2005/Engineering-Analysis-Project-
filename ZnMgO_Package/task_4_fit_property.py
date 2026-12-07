def fit_property(compositions, property_values, target, order=3):
    n = len(compositions)
    number_of_nodes = order + 1

    bracket = -1
    for i in range(n - 1):
        low_side = property_values[i] - target
        high_side = property_values[i + 1] - target
        if low_side * high_side <= 0:
            bracket = i
            break

    if bracket == -1:
        return None

    start = bracket - (order - 1) // 2
    if start < 0:
        start = 0
    if start > n - number_of_nodes:
        start = n - number_of_nodes

    x_nodes = []
    y_nodes = []
    for k in range(start, start + number_of_nodes):
        x_nodes.append(compositions[k])
        y_nodes.append(property_values[k])

    return x_nodes, y_nodes, compositions[bracket], compositions[bracket + 1]
