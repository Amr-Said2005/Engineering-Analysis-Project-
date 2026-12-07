from task_4_newton_interpolation import newton_interpolation

x_target = 2
true_value = 0.6931472
tolerance = 0.000001

cases = [
    ["Linear, x = 1, 6", [1, 6], [0, 1.7917595], 0.3583519],
    ["Linear, x = 1, 4", [1, 4], [0, 1.3862944], 0.4620981],
    ["Quadratic, x = 1, 4, 6", [1, 4, 6], [0, 1.3862944, 1.7917595], 0.5658444],
    ["Cubic, x = 1, 4, 6, 5", [1, 4, 6, 5], [0, 1.3862944, 1.7917595, 1.6094379], 0.6287686],
]

print("Validation of Newton interpolation (1st, 2nd and 3rd order)")
print("Example: estimate ln(2) from known points (Chapra and Canale, Examples 18.1 to 18.3)")
print(f"True value: ln(2) = {true_value:.7f}")
print()
print(f"{'Case':<26}{'Book':>12}{'Ours':>12}{'True error %':>15}{'Result':>9}")

for case in cases:
    name = case[0]
    x_points = case[1]
    y_points = case[2]
    book_answer = case[3]

    our_answer = newton_interpolation(x_points, y_points, x_target)

    difference = our_answer - book_answer
    if difference < 0:
        difference = -difference

    true_error = (true_value - our_answer) / true_value * 100

    if difference < tolerance:
        result = "PASS"
    else:
        result = "FAIL"

    print(f"{name:<26}{book_answer:>12.7f}{our_answer:>12.7f}{true_error:>15.2f}{result:>9}")
