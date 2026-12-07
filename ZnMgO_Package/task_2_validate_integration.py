from task_2_simpson_integration import simpson_integration
from task_2_trapezoidal_integration import trapezoidal_integration


def f(x):
    return 0.2 + 25 * x - 200 * x ** 2 + 675 * x ** 3 - 900 * x ** 4 + 400 * x ** 5


a = 0
b = 0.8
true_value = 1.640533
tolerance = 0.000001

cases = [
    ["Trapezoidal", "Ex. 21.1, single", 1, 0.172800],
    ["Trapezoidal", "Ex. 21.2, n = 2", 2, 1.068800],
    ["Trapezoidal", "Ex. 21.2, n = 4", 4, 1.484800],
    ["Simpson", "Ex. 21.4, 1/3 rule", 2, 1.367467],
    ["Simpson", "Ex. 21.5, n = 4", 4, 1.623467],
    ["Simpson", "Ex. 21.6, 3/8 rule", 3, 1.519170],
    ["Simpson", "Ex. 21.7, 1/3 + 3/8", 5, 1.645077],
]

print("Validation of trapezoidal and Simpson integration")
print("Example: integral of 0.2 + 25x - 200x^2 + 675x^3 - 900x^4 + 400x^5 from 0 to 0.8")
print(f"(Chapra and Canale, Examples 21.1 to 21.7), exact value = {true_value}")
print()
print(f"{'Method':<13}{'Case':<22}{'n':>3}{'Book':>11}{'Ours':>11}{'True error %':>14}{'Result':>8}")

for case in cases:
    method = case[0]
    name = case[1]
    n = case[2]
    book_answer = case[3]

    h = (b - a) / n
    x_points = []
    y_points = []
    for i in range(n + 1):
        x = a + i * h
        x_points.append(x)
        y_points.append(f(x))

    if method == "Trapezoidal":
        our_answer = trapezoidal_integration(x_points, y_points)
    else:
        our_answer = simpson_integration(x_points, y_points)

    difference = our_answer - book_answer
    if difference < 0:
        difference = -difference

    true_error = (true_value - our_answer) / true_value * 100

    if difference < tolerance:
        result = "PASS"
    else:
        result = "FAIL"

    print(f"{method:<13}{name:<22}{n:>3}{book_answer:>11.6f}{our_answer:>11.6f}{true_error:>14.2f}{result:>8}")
