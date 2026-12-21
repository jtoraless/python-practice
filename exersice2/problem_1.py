def sum_or_prodcut(number1, number2):
    if number1 * number2 <= 1000:
        return number1 * number2
    else:
        return number1 + number2


print(sum_or_prodcut(40, 30))