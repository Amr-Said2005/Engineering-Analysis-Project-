import math
from task_5_newton_raphson import newton_raphson
from task_5_newton_slope import newton_slope

tolerance = 0.000001

print("Validation of Newton-Raphson")
print("Examples: f(x) = e^-x - x from x0 = 0 (Chapra and Canale, Example 6.2)")
print("          f(x) = x^2 - 2 from x0 = 3 and from x0 = -2")
print()
print(f"{'Case':<26}{'True root':>12}{'Ours':>12}{'Result':>8}")

cases = [
    ["e^-x - x, x0 = 0", lambda x: math.exp(-x) - x, lambda x: -math.exp(-x) - 1, 0, 0.56714329],
    ["x^2 - 2, x0 = 3", lambda x: x * x - 2, lambda x: 2 * x, 3, 1.41421356],
    ["x^2 - 2, x0 = -2", lambda x: x * x - 2, lambda x: 2 * x, -2, -1.41421356],
]

for case in cases:
    name = case[0]
    f = case[1]
    df = case[2]
    x0 = case[3]
    true_root = case[4]

    our_root = newton_raphson(f, df, x0, es=0.000001)

    difference = our_root - true_root
    if difference < 0:
        difference = -difference

    if difference < tolerance:
        result = "PASS"
    else:
        result = "FAIL"

    print(f"{name:<26}{true_root:>12.8f}{our_root:>12.8f}{result:>8}")

print()
print("Zero slope, x^2 - 2 from x0 = 0 returns:", newton_raphson(lambda x: x * x - 2, lambda x: 2 * x, 0))

print()
print("Validation of the slope of the Newton polynomials")
print("Each polynomial passes through points of a function it can reproduce exactly")
print()
print(f"{'Case':<34}{'Exact':>10}{'Ours':>12}{'Result':>8}")

slope_cases = [
    ["Linear, y = 3x + 1, at x = 2", [0, 1], [1, 4], 2, 3],
    ["Quadratic, y = x^2, at x = 1.5", [0, 1, 3], [0, 1, 9], 1.5, 3],
    ["Cubic, y = x^3 - 2x + 1, at x = 2.5", [0, 1, 3, 4], [1, 0, 22, 57], 2.5, 16.75],
]

for case in slope_cases:
    name = case[0]
    x_nodes = case[1]
    y_nodes = case[2]
    x = case[3]
    exact = case[4]

    our_slope = newton_slope(x_nodes, y_nodes, x)

    difference = our_slope - exact
    if difference < 0:
        difference = -difference

    if difference < tolerance:
        result = "PASS"
    else:
        result = "FAIL"

    print(f"{name:<34}{exact:>10.4f}{our_slope:>12.6f}{result:>8}")
