# Bucles anidados bucle dentro de otro bucle. (nested loops)

for row in range(5, 0, -1): #Row from 1 to 5 == 0, 1, 2, 3, 4, 5
    for _ in range(row):
        print(row, end= "")
    print()
