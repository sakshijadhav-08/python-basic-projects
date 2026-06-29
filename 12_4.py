class Student:

    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks_list = []

    def add_mark(self, mark):
        try:
            mark = float(mark)

            if mark < 0 or mark > 100:
                print("Invalid Marks")
            else:
                self.marks_list.append(mark)

        except ValueError:
            print("Enter Numbers Only")

    def get_average(self):
        if len(self.marks_list) == 0:
            return 0
        return sum(self.marks_list) / len(self.marks_list)

    def display_info(self):
        print("\nStudent Name :", self.name)
        print("Roll Number :", self.roll_no)
        print("Marks :", self.marks_list)
        print("Average :", self.get_average())


name = input("Enter Student Name : ")
roll = input("Enter Roll Number : ")

s = Student(name, roll)

for i in range(5):
    mark = input("Enter Mark : ")
    s.add_mark(mark)

s.display_info()