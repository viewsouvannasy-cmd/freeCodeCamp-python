def hanoi_solver(num):

    current_state = [[num - i for i in range(num)], [], []]
    total_rows = 2**num - 1
    result = f"{[num - i for i in range(num)]} [] []\n"

    current_one = "left"

    for row in range(total_rows):
        left = current_state[0]
        mid = current_state[1]
        right = current_state[2]

        top_value_left = left[-1] if left else 0
        top_value_mid = mid[-1] if mid else 0
        top_value_right = right[-1] if right else 0

        if row % 2 == 0:
            if num % 2 == 0:
                if current_one == "left":
                    mid.append(left.pop())
                    current_one = "mid"
                elif current_one == "mid":
                    right.append(mid.pop())

                    current_one = "right"
                elif current_one == "right":
                    left.append(right.pop())
                    current_one = "left"
            else:
                if current_one == "left":
                    right.append(left.pop())
                    current_one = "right"
                elif current_one == "right":
                    mid.append(right.pop())
                    current_one = "mid"
                elif current_one == "mid":
                    left.append(mid.pop())
                    current_one = "left"

        else:
            if current_one == "left":
                if top_value_mid == 0:
                    mid.append(top_value_right)
                    right.pop()
                elif top_value_right == 0:
                    right.append(top_value_mid)
                    mid.pop()
                else:
                    if top_value_mid > top_value_right:
                        mid.append(top_value_right)
                        right.pop()
                    else:
                        right.append(top_value_mid)
                        mid.pop()

            elif current_one == "mid":
                if top_value_left == 0:
                    left.append(top_value_right)
                    right.pop()
                elif top_value_right == 0:
                    right.append(top_value_left)
                    left.pop()
                else:
                    if top_value_left > top_value_right:
                        left.append(top_value_right)
                        right.pop()
                    else:
                        right.append(top_value_left)
                        left.pop()

            elif current_one == "right":
                if top_value_mid == 0:
                    mid.append(top_value_left)
                    left.pop()
                elif top_value_left == 0:
                    left.append(top_value_mid)
                    mid.pop()
                else:
                    if top_value_mid > top_value_left:
                        mid.append(top_value_left)
                        left.pop()
                    else:
                        left.append(top_value_mid)
                        mid.pop()

        new_line = "" if row + 1 == total_rows else "\n"

        result += f"{left} {mid} {right}{new_line}"

    return result


print(hanoi_solver(5))
