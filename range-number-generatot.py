def range_of_number(start_num: int, end_num: int):

    if start_num == end_num:
        return [end_num]

    num_list = range_of_number(start_num + 1, end_num)
    num_list.insert(0, start_num)
    return num_list


print(range_of_number(3, 3))
