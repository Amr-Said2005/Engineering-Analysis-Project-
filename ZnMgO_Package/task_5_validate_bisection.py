from task_5_bisection import bisection


def f(x):
    return x ** 2 - 2


root = bisection(f, 1, 3, es=0.5)
print("Validation: f(x) = x^2 - 2 on [1, 3], stopping error 0.5%")
print("Lecture answer: 1.4180")
print("Our answer:    ", round(root, 4))
print()
print("No sign change, x^2 + 1 on [0, 2]:", bisection(lambda x: x ** 2 + 1, 0, 2))
print("Root at an end point, x on [0, 1]:", bisection(lambda x: x, 0, 1))
