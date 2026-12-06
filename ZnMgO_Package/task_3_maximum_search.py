def find_max(values):
    largest = values[0]
    largest_index = 0
    for i in range(1, len(values)):
        if values[i] > largest:
            largest = values[i]
            largest_index = i
    return largest, largest_index
