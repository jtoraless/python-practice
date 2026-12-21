def cut_string(word, n):
    print(f"Removing {n} characters from: {word}")
    cut = word[n:]
    return cut


print(cut_string('jose', 2))