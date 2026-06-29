import math
import random

history = {}

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b


while True:

    print("\n----- SMART CALCULATOR -----")
    print("1. Basic Arithmetic")
    print("2. Scientific Calculation")
    print("3. Generate Random Number")
    print("4. Store Result")
    print("5. View History")
    print("6. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":

        try:
            num1 = float(input("Enter First Number : "))
            num2 = float(input("Enter Second Number : "))

            print("1.Add")
            print("2.Subtract")
            print("3.Multiply")
            print("4.Divide")

            op = input("Choose Operation : ")

            if op == "1":
                result = add(num1, num2)

            elif op == "2":
                result = sub(num1, num2)

            elif op == "3":
                result = mul(num1, num2)

            elif op == "4":
                result = div(num1, num2)

            else:
                print("Invalid Operation")
                continue

            print("Result :", result)

        except ZeroDivisionError:
            print("Cannot Divide By Zero")

        except ValueError:
            print("Invalid Input")

    elif choice == "2":

        try:
            num = float(input("Enter Number : "))

            print("Square Root :", math.sqrt(num))
            print("Power 2 :", math.pow(num, 2))

        except ValueError:
            print("Invalid Number")

    elif choice == "3":

        result = random.randint(1, 100)
        print("Random Number :", result)

    elif choice == "4":

        time = input("Enter Timestamp : ")

        history[time] = result

        print("Result Stored")

    elif choice == "5":

        if len(history) == 0:
            print("No History")

        else:
            for key, value in history.items():
                print(key, ":", value)

    elif choice == "6":

        print("Program Ended")
        break

    else:
        print("Invalid Choice")