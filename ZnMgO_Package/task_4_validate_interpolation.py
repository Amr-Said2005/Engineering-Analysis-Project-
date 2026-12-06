from task_4_cubic_interpolation import cubic_interpolation

x_target = 2
true_value = 0.6931472
tolerance = 0.000001

cases = [
    ["Cubic, x = 1, 4, 6, 5", [1, 4, 6, 5], [0, 1.3862944, 1.7917595, 1.6094379], 0.6287686],
]

print("Validation of Newton interpolation")
print("Example: estimate ln(2) from known points (Chapra and Canale, Example 18.3)")
print(f"True value: ln(2) = {true_value:.7f}")
print()
print(f"{'Case':<26}{'Book':>12}{'Ours':>12}{'True error %':>15}{'Result':>9}")

for case in cases:
    name = case[0]
    x_points = case[1]
    y_points = case[2]
    book_answer = case[3]

    our_answer = cubic_interpolation(x_points, y_points, x_target)

    difference = our_answer - book_answer
    if difference < 0:
        difference = -difference

    true_error = (true_value - our_answer) / true_value * 100

    if difference < tolerance:
        result = "PASS"
    else:
        result = "FAIL"

    print(f"{name:<26}{book_answer:>12.7f}{our_answer:>12.7f}{true_error:>15.2f}{result:>9}")
