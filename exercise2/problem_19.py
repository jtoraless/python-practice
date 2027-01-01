# Dry run

numbers = [12, 13, 42, 53, 32, 12]

for number in numbers:
    print(number + 2)

print()

# Dry run bytes to bits excercise 

bytes_list = [2, 4, 8, 16, 32]

for byte in bytes_list:
    bits = byte * 8
    print(f"{byte} bytes = {bits} bits")

print()


# More loops  :-) 
n = 4
for i in range(1, n):
    print(i)

name = ['mark', 'jhon', 'kurt', 'paul']

for names in name:
    print(names)

# Counters 

numbers = [12, 13, 42, 53, 32, 12]
count = 0 

for num in numbers:
    if num > 15:
        count += 1

print(count)
print()

# ram cal 
ram_modules = [8, 16, 8, 32, 16]
total_ram = 0

for module in ram_modules:
    total_ram += module


print(f"Total RAM: {total_ram}")
print()

# Temperature alert

temperatures = [45, 62, 78, 85, 92, 55, 81]
counter_alert = 0 

for grades in temperatures:
    if grades > 80:
        counter_alert += 1 

print(f"Hihg temperature alerts: {counter_alert}")
print()

# server clasification 

cpu_usage = [25, 85, 45, 92, 15, 78, 60]

count_low = 0
count_medium = 0  
count_high= 0 

low = 40 
high = 80 

for usage in cpu_usage:
    if usage < low: 
        count_low += 1
    elif usage >= high: 
        count_high += 1
    else:
        count_medium += 1

if count_low + count_medium + count_high == len(cpu_usage):
    print(f"Low usage: {count_low}")
    print(f"Medium usage: {count_medium}")
    print(f"High usage: {count_high}")
else:
    print("ERROR")