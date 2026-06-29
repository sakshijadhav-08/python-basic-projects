import random
import math

try:

    numbers = set()

    while len(numbers) < 10:
        num = int(input("Enter Number : "))

        if num in numbers:
            print("Duplicate Number! Enter another number.")
        else:
            numbers.add(num)

    print("Unique Numbers :", numbers)

    tup = tuple(numbers)

    print("Tuple :", tup)

    print("3 Random Numbers :", random.sample(tup, 3))

    total = sum(tup)

    print("Square Root of Sum :", math.sqrt(total))

except ValueError:
    print("Invalid Input")

except Exception as e:
    print("Error :", e)