def simpson_13(x, y, start, end):
    h = (x[end] - x[start]) / (end - start)
    total = y[start] + y[end]
    for i in range(start + 1, end):
        if (i - start) % 2 == 1:
            total = total + 4 * y[i]
        else:
            total = total + 2 * y[i]
    return h * total / 3
