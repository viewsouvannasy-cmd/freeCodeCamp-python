def solve_n_queens(n: int) -> list[list[int]]:
    if n < 1:
        return []

    solutions: list[list[int]] = []
    board: list[int] = []

    cols: set[int] = set()
    main_diags: set[int] = set()  # row - col
    anti_diags: set[int] = set()  # row + col

    def backtrack(row: int) -> None:
        if row == n:
            solutions.append(board.copy())
            return

        for col in range(n):
            d1 = row - col
            d2 = row + col

            if col in cols or d1 in main_diags or d2 in anti_diags:
                continue

            board.append(col)
            cols.add(col)
            main_diags.add(d1)
            anti_diags.add(d2)

            backtrack(row + 1)

            board.pop()
            cols.remove(col)
            main_diags.remove(d1)
            anti_diags.remove(d2)

    backtrack(0)
    return solutions


print(solve_n_queens(2))
