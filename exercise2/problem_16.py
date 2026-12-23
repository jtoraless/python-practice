def is_palindrome_or_not(number):
    str_number = str(number)
    if str_number == str_number[::-1]:
        return True
    else:
        return False 


print(is_palindrome_or_not(121))

