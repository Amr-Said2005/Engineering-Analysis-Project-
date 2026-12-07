from task_1_differentiation import youngs_modulus


def f(x):
    return -0.1 * x ** 4 - 0.15 * x ** 3 - 0.5 * x ** 2 - 0.25 * x + 1.2


tolerance = 0.000001

cases = [
    ["x^2 at x = 1, h = 0.1", [1.0, 1.1, 1.2], 1, 2.1, 2.0],
    ["x^2 at x = 1, h = 0.1", [1.0, 1.1, 1.2], 2, 2.0, 2.0],
    ["Ex. 4.4, h = 0.5", [0.5, 1.0, 1.5], 1, -1.45, -0.9125],
    ["Ex. 4.4, h = 0.25", [0.5, 0.75, 1.0], 1, -1.154688, -0.9125],
    ["Ex. 23.1, h = 0.25", [0.5, 0.75, 1.0], 2, -0.859375, -0.9125],
]

print("Validation of forward-difference differentiation")
print("Examples: f(x) = x^2, and f(x) = -0.1x^4 - 0.15x^3 - 0.5x^2 - 0.25x + 1.2 at x = 0.5")
print("(Chapra and Canale, Examples 4.4 and 23.1)")
print()
print(f"{'Case':<22}{'Order':>7}{'Book':>12}{'Ours':>12}{'True error %':>14}{'Result':>8}")

for case in cases:
    name = case[0]
    x_points = case[1]
    order = case[2]
    book_answer = case[3]
    true_value = case[4]

    y_points = []
    for x in x_points:
        if name[0] == "x":
            y_points.append(x * x)
        else:
            y_points.append(f(x))

    our_answer = youngs_modulus(x_points, y_points, order)

    difference = our_answer - book_answer
    if difference < 0:
        difference = -difference

    true_error = (true_value - our_answer) / true_value * 100

    if difference < tolerance:
        result = "PASS"
    else:
        result = "FAIL"

    if order == 1:
        order_text = "O(h)"
    else:
        order_text = "O(h^2)"

    print(f"{name:<22}{order_text:>7}{book_answer:>12.6f}{our_answer:>12.6f}{true_error:>14.2f}{result:>8}")

print()
print("Invalid order 3 returns:", youngs_modulus([1.0, 1.1, 1.2], [1.0, 1.21, 1.44], 3))
