def fibonacci(n):
    sequence = [0, 1]

    if n < 2:
        return sequence[n]

    for i in range(2, n + 1):
        num = sequence[i - 2] + sequence[i - 1]
        sequence.append(num)

    return sequence[-1]


fibonacci(15)
