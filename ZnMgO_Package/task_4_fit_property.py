def fit_property(compositions, property_values, target):
    n = len(compositions)

    bracket = -1
    for i in range(n - 1):
        low_side = property_values[i] - target
        high_side = property_values[i + 1] - target
        if low_side * high_side <= 0:
            bracket = i
            break

    if bracket == -1:
        return None

    start = bracket - 1
    if start < 0:
        start = 0
    if start > n - 4:
        start = n - 4

    x_nodes = []
    y_nodes = []
    for k in range(start, start + 4):
        x_nodes.append(compositions[k])
        y_nodes.append(property_values[k])

    return x_nodes, y_nodes, compositions[bracket], compositions[bracket + 1]
