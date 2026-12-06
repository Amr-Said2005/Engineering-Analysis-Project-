from task_4_cubic_interpolation import cubic_interpolation


def interpolate_curve(compositions, all_stresses, x):
    n = len(compositions)

    if x < compositions[0] or x > compositions[n - 1]:
        return None

    interval = 0
    for i in range(n - 1):
        if compositions[i] <= x <= compositions[i + 1]:
            interval = i
            break

    start = interval - 1
    if start < 0:
        start = 0
    if start > n - 4:
        start = n - 4

    x_nodes = []
    for k in range(start, start + 4):
        x_nodes.append(compositions[k])

    new_stresses = []
    number_of_strains = len(all_stresses[start])
    for k in range(start + 1, start + 4):
        if len(all_stresses[k]) < number_of_strains:
            number_of_strains = len(all_stresses[k])
    for j in range(number_of_strains):
        y_nodes = []
        for k in range(start, start + 4):
            y_nodes.append(all_stresses[k][j])
        new_stresses.append(cubic_interpolation(x_nodes, y_nodes, x))

    return new_stresses
