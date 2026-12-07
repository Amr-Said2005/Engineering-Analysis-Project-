from task_4_newton_interpolation import newton_interpolation


def interpolate_curve(compositions, all_stresses, x, order=3):
    n = len(compositions)
    number_of_nodes = order + 1

    if x < compositions[0] or x > compositions[n - 1]:
        return None

    interval = 0
    for i in range(n - 1):
        if compositions[i] <= x <= compositions[i + 1]:
            interval = i
            break

    start = interval - (order - 1) // 2
    if start < 0:
        start = 0
    if start > n - number_of_nodes:
        start = n - number_of_nodes

    x_nodes = []
    for k in range(start, start + number_of_nodes):
        x_nodes.append(compositions[k])

    new_stresses = []
    number_of_strains = len(all_stresses[start])
    for k in range(start + 1, start + number_of_nodes):
        if len(all_stresses[k]) < number_of_strains:
            number_of_strains = len(all_stresses[k])
    for j in range(number_of_strains):
        y_nodes = []
        for k in range(start, start + number_of_nodes):
            y_nodes.append(all_stresses[k][j])
        new_stresses.append(newton_interpolation(x_nodes, y_nodes, x))

    return new_stresses
