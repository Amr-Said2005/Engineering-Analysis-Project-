def youngs_modulus(strain, stress, order):
    h = strain[1] - strain[0]
    if order == 1:
        slope = (stress[1] - stress[0]) / h
    elif order == 2:
        slope = (-3 * stress[0] + 4 * stress[1] - stress[2]) / (2 * h)
    else:
        return None
    return slope
