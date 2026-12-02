def count_numbers(numbers):
    counts = {}
    for i in numbers:
        if i in counts:
            counts[i] = counts[i] + 1
        else:
            counts[i] = 1
    return counts