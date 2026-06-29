try:

    square = lambda x: x * x

    numbers = range(1, 21)

    squares = []

    for i in numbers:
        squares.append(square(i))

    print("All Squares")
    print(squares)

    print("\nEven Squares")

    for i in squares:
        if i % 2 == 0:
            print(i)

except Exception:
    print("An Error Occurred")