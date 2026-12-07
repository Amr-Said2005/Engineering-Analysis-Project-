from task_1_differentiation import youngs_modulus
from task_2_simpson_integration import simpson_integration
from task_2_trapezoidal_integration import trapezoidal_integration
from task_3_maximum_search import find_max


def mechanical_properties(strain, stress, derivative_order, integration_method):
    slope = youngs_modulus(strain, stress, derivative_order)
    if slope is None:
        return None
    youngs = slope * 100

    if integration_method == "simpson":
        area = simpson_integration(strain, stress)
    elif integration_method == "trapezoidal":
        area = trapezoidal_integration(strain, stress)
    else:
        return None
    toughness = area / 100

    strength, peak_index = find_max(stress)

    return youngs, toughness, strength
