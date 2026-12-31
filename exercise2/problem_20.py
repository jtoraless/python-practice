# Nested loop
for i in range(1,11):
    for j in range(1,11):
        print(i * j, end="")
    print()


rows = 5
# Outer lopp
for i in range(1, rows + 1):
    #inner loop
    for j in range(1, i + 1):
        print("*", end='')
    print()

names = ['kelly', 'jessa', 'emma']

for name in names:
    count = 0
    while count < 5:
        print(name , end='')
        count +=1
    print()