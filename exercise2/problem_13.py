num_list = [10, 20, 33, 46, 55]
num_divided_by_5 = []

for i in range(len(num_list)):
    if num_list[i] % 5 == 0: 
        num_divided_by_5.append(num_list[i])

print(f"Divisible by 5: {num_divided_by_5}")         