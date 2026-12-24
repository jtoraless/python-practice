altura = 5

for row in range(1, altura + 1):

    for _ in range(altura - row):
        print(" ", end="")

    for _ in range(2 * row - 1):
        print("*", end="")

    print()

for _ in range(2):
    print(" " * (altura - 1) + "|")

print("\nMerry Christmas 2026!")