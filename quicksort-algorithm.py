def quick_sort(array):
    if len(array) <= 1:
        return array

    pivot = array[0]
    left_list = []
    mid_list = []
    right_list = []

    for i in array:
        if pivot > i:
            left_list.append(i)
        elif pivot == i:
            mid_list.append(i)
        else:
            right_list.append(i)

    return quick_sort(left_list) + mid_list + quick_sort(right_list)


print(quick_sort([20, 3, 14, 1, 5]))
