previus = 0 

for number in range(10):
    print(f"Current: {number} Previus: {previus} Sum: {number + previus}")
    previus = number 
