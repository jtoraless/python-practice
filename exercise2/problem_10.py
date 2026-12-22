nums = [45, 2, 89, 12, 7]
lower_number = nums[0]
max_number = nums[0]

for numbers in nums:
    if lower_number > numbers:
        lower_number = numbers
    elif max_number < numbers:
        max_number = numbers

print(f"Original list: {nums}")
print(f"The lower is {lower_number} and the max is {max_number}")