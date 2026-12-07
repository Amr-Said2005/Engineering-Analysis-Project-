import os
from load_database import load_database
from task_4_fit_property import fit_property
from task_4_newton_interpolation import newton_interpolation
from task_5_bisection import bisection
from task_5_newton_raphson import newton_raphson
from task_5_newton_slope import newton_slope
from task_6_interpolate_curve import interpolate_curve
from task_6_plot_stress_strain import plot_stress_strain
from task_7_mechanical_properties import mechanical_properties


def main():
    package_folder = os.path.dirname(os.path.abspath(__file__))
    database = load_database(os.path.join(package_folder, "Stress_strain_dataset"))
    if database is None:
        print("The program cannot run without the database.")
        return
    compositions, strain, all_stresses = database

    print("=" * 64)
    print("  Zn(1-x)Mg(x)O materials design package")
    print("  Finds the Mg content x that gives one desired property")
    print("=" * 64)

    print()
    print("Which property do you want to set?")
    print("  1. Young's modulus (GPa)")
    print("  2. Toughness (GJ/m^3)")
    print("  3. Ultimate tensile strength (GPa)")
    property_choice = input("Enter 1, 2 or 3: ").strip()
    while property_choice not in ["1", "2", "3"]:
        property_choice = input("Please enter 1, 2 or 3: ").strip()

    if property_choice == "1":
        property_name = "Young's modulus"
        unit = "GPa"
    elif property_choice == "2":
        property_name = "Toughness"
        unit = "GJ/m^3"
    else:
        property_name = "Ultimate tensile strength"
        unit = "GPa"

    print()
    print("Order of the derivative for Young's modulus:")
    print("  1. O(h)   forward difference")
    print("  2. O(h^2) forward difference")
    order_choice = input("Enter 1 or 2: ").strip()
    while order_choice not in ["1", "2"]:
        order_choice = input("Please enter 1 or 2: ").strip()
    derivative_order = int(order_choice)

    print()
    print("Integration method for toughness:")
    print("  1. Simpson's rule")
    print("  2. Trapezoidal rule")
    method_choice = input("Enter 1 or 2: ").strip()
    while method_choice not in ["1", "2"]:
        method_choice = input("Please enter 1 or 2: ").strip()
    if method_choice == "1":
        integration_method = "simpson"
        method_name = "Simpson's rule"
    else:
        integration_method = "trapezoidal"
        method_name = "Trapezoidal rule"

    print()
    print("Order of the Newton interpolating polynomial:")
    print("  1. 1st order (linear, 2 compositions)")
    print("  2. 2nd order (quadratic, 3 compositions)")
    print("  3. 3rd order (cubic, 4 compositions)")
    interpolation_choice = input("Enter 1, 2 or 3: ").strip()
    while interpolation_choice not in ["1", "2", "3"]:
        interpolation_choice = input("Please enter 1, 2 or 3: ").strip()
    interpolation_order = int(interpolation_choice)
    if interpolation_order == 1:
        order_name = "1st-order (linear)"
    elif interpolation_order == 2:
        order_name = "2nd-order (quadratic)"
    else:
        order_name = "3rd-order (cubic)"

    print()
    print("Root-finding method for the composition:")
    print("  1. Bisection")
    print("  2. Newton-Raphson")
    root_choice = input("Enter 1 or 2: ").strip()
    while root_choice not in ["1", "2"]:
        root_choice = input("Please enter 1 or 2: ").strip()

    property_values = []
    for k in range(len(compositions)):
        youngs, toughness, strength = mechanical_properties(strain, all_stresses[k], derivative_order, integration_method)
        if property_choice == "1":
            property_values.append(youngs)
        elif property_choice == "2":
            property_values.append(toughness)
        else:
            property_values.append(strength)

    lowest = property_values[0]
    highest = property_values[0]
    for value in property_values:
        if value < lowest:
            lowest = value
        if value > highest:
            highest = value

    print()
    print(f"{property_name} of the database curves:")
    for k in range(len(compositions)):
        print(f"  x = {compositions[k] * 100:6.2f} %   {property_values[k]:10.4f} {unit}")
    print(f"Achievable range: {lowest:.4f} to {highest:.4f} {unit}")

    fit = None
    while fit is None:
        print()
        text = input(f"Enter the desired {property_name} in {unit}: ").strip()
        try:
            target = float(text)
        except ValueError:
            print("That is not a number. Please try again.")
            continue
        fit = fit_property(compositions, property_values, target, interpolation_order)
        if fit is None:
            print(f"{target} {unit} cannot be reached by Zn(1-x)Mg(x)O.")
            print(f"Please choose a value between {lowest:.4f} and {highest:.4f} {unit}.")

    x_nodes, y_nodes, x_low, x_high = fit
    tolerance = 0.0001
    target_function = lambda x: newton_interpolation(x_nodes, y_nodes, x) - target
    slope_function = lambda x: newton_slope(x_nodes, y_nodes, x)

    x_found = None
    root_name = "Bisection"
    if root_choice == "2":
        root_name = "Newton-Raphson"
        start_guess = (x_low + x_high) / 2
        x_found = newton_raphson(target_function, slope_function, start_guess, es=tolerance)
        if x_found is not None:
            if x_found < x_low or x_found > x_high:
                x_found = None
        if x_found is None:
            print()
            print("Newton-Raphson did not converge inside the interval, so bisection was used instead.")
            root_name = "Bisection (Newton-Raphson did not converge)"

    if x_found is None:
        x_found = bisection(target_function, x_low, x_high, es=tolerance)
    if x_found is None:
        low_gap = target_function(x_low)
        high_gap = target_function(x_high)
        if low_gap * low_gap <= high_gap * high_gap:
            x_found = x_low
        else:
            x_found = x_high

    new_stresses = interpolate_curve(compositions, all_stresses, x_found, interpolation_order)
    youngs, toughness, strength = mechanical_properties(strain, new_stresses, derivative_order, integration_method)

    print()
    print("=" * 64)
    print("  RESULT")
    print("=" * 64)
    print(f"Optimal composition: x = {x_found:.5f}  ({x_found * 100:.3f} % Mg)")
    print(f"Alloy: Zn{1 - x_found:.3f}Mg{x_found:.3f}O")
    print()
    print("Mechanical properties of the designed alloy:")
    print(f"  Young's modulus            {youngs:10.4f} GPa")
    print(f"  Toughness                  {toughness:10.4f} GJ/m^3")
    print(f"  Ultimate tensile strength  {strength:10.4f} GPa")
    print(f"  Requested {property_name}: {target} {unit}")

    print()
    print("Numerical methods used:")
    if derivative_order == 1:
        print("  Young's modulus: O(h) forward difference at zero strain")
    else:
        print("  Young's modulus: O(h^2) three-point forward difference at zero strain")
    print(f"  Toughness: {method_name} over the whole curve (0 to {strain[len(strain) - 1]:.1f} % strain)")
    print("  Ultimate strength: systematic comparison of every stress value")
    node_text = ""
    for k in range(len(x_nodes)):
        node_text = node_text + f"{x_nodes[k] * 100:.1f} % "
    print(f"  Property versus x: {order_name} Newton interpolating polynomial through x = {node_text}")
    print(f"  Composition: {root_name} on [{x_low * 100:.1f} %, {x_high * 100:.1f} %], stopping error {tolerance} %")
    print(f"  Stress-strain curve: {order_name} Newton interpolation at each of the {len(strain)} strain values")
    print("=" * 64)

    plot_stress_strain(strain, new_stresses, x_found, all_stresses[0], all_stresses[len(all_stresses) - 1])


if __name__ == "__main__":
    main()
