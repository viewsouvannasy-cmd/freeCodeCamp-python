def verify_card_number(num):

    clean_num = num.replace("-", "").replace(" ", "")
    is_even_num = len(clean_num) % 2 == 0
    double_num = []

    if not is_even_num:
        for i in range(len(clean_num)):
            if (i + 1) % 2 == 0:
                double_num.append(int(clean_num[i]) * 2)
                continue

            double_num.append(int(clean_num[i]))
    else:
        for i in range(len(clean_num)):
            if i % 2 == 0:
                double_num.append(int(clean_num[i]) * 2)
                continue

            double_num.append(int(clean_num[i]))

    for i in range(len(double_num)):
        if double_num[i] > 9:
            double_num[i] = double_num[i] - 9

    sum_number = sum(double_num)

    if sum_number % 10 == 0:
        return "VALID!"
    else:
        return "INVALID!"


# verify_card_number("453914889")
verify_card_number("4111-1111-1111-1111")
