import math

try:

    sentence = input("Enter a Sentence : ")

    words = sentence.split()

    unique_words = set(words)

    sorted_words = sorted(unique_words)

    print("\nUnique Words")

    for word in sorted_words:
        print(word)

    total = len(unique_words)

    print("\nUnique Words Count :", total)

    print("Count Raised to Power 2 :", math.pow(total, 2))

except Exception:
    print("Invalid Input")