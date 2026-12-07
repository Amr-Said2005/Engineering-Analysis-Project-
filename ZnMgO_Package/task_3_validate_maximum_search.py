from task_3_maximum_search import find_max

cases = [
    ["Peak in the middle", [0, 4.1, 8.0, 10.5, 9.2, 7.0], 10.5, 3],
    ["Largest value first", [9, 1, 2, 3], 9, 0],
    ["Largest value last", [1, 2, 3, 12], 12, 3],
    ["Single value", [5], 5, 0],
    ["All negative", [-3, -1, -2], -1, 1],
    ["Repeated maximum", [2, 7, 7, 1], 7, 1],
]

print("Validation of the maximum search by systematic comparison")
print("Lists with a known largest value and position")
print()
print(f"{'Case':<22}{'Expected':>10}{'Ours':>8}{'Index':>8}{'Ours':>8}{'Result':>8}")

for case in cases:
    name = case[0]
    values = case[1]
    expected_value = case[2]
    expected_index = case[3]

    our_value, our_index = find_max(values)

    if our_value == expected_value and our_index == expected_index:
        result = "PASS"
    else:
        result = "FAIL"

    print(f"{name:<22}{expected_value:>10}{our_value:>8}{expected_index:>8}{our_index:>8}{result:>8}")
