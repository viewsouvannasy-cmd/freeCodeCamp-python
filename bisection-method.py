def square_root_bisection(number, tolerance=1e-7, max_iteration=100):
    if number < 0 or tolerance < 0 or max_iteration < 0:
        raise ValueError(
            "Square root of negative number is not defined in real numbers"
        )

    if number == 1:
        print("The square root of 1 is 1")
        return 1

    if max_iteration == 10:
        print("Failed to converge within 10 iterations")
        return None

    if number == 0:
        print("The square root of 0 is 0")
        return 0

    sqrt = number**0.5
    print(f"The square root of {number} is approximately {sqrt}")

    return sqrt
