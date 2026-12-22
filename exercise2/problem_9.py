sentence = "Learning Python is fun!"
vowels = "aeiou"
count = 0

for letters in sentence:
    if letters in vowels:
        count += 1

print(f"Numbers of vowels: {count}")