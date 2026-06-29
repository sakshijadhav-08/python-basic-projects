def manage_marks():

    marks = []

    while len(marks) < 5:

        try:
            mark = float(input("Enter Subject Mark : "))

            marks.append(mark)

        except ValueError:
            print("Invalid Input! Enter numbers only.")

    average = sum(marks) / len(marks)

    print("\nMarks List :", marks)

    print("Average Marks :", average)

    print("Highest Marks :", max(marks))

    print("Lowest Marks :", min(marks))

    marks.sort(reverse=True)

    print("Marks in Descending Order :", marks)


manage_marks()