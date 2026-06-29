def student_database():

    students = {}

    while True:

        print("\n1. Add Student")
        print("2. Search Student")
        print("3. Display All Students")
        print("4. Exit")

        choice = input("Enter Choice : ")

        if choice == "1":

            try:
                roll = int(input("Enter Roll Number : "))
                name = input("Enter Name : ")
                age = int(input("Enter Age : "))
                city = input("Enter City : ")

                students.update({
                    roll: {
                        "Name": name,
                        "Age": age,
                        "City": city
                    }
                })

                print("Student Added")

            except ValueError:
                print("Invalid Input")

        elif choice == "2":

            try:
                roll = int(input("Enter Roll Number : "))
                data = students.get(roll)

                if data:
                    print(data)
                else:
                    print("Student Not Found")

            except ValueError:
                print("Invalid Roll Number")

        elif choice == "3":

            if len(students) == 0:
                print("No Records")

            else:
                for roll, data in students.items():
                    print("\nRoll :", roll)
                    print("Name :", data["Name"])
                    print("Age :", data["Age"])
                    print("City :", data["City"])

        elif choice == "4":
            print("Program Ended")
            break

        else:
            print("Invalid Choice")


student_database()