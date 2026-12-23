def first_last_same(number_list):
    if number_list[0] == number_list[-1]:
        return True
    else:
        return False


number_x = [10, 20, 30, 40, 10]
number_y = [75, 65, 35, 75, 30]

print(first_last_same(number_x), first_last_same(number_y))