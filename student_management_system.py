class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Fail"

    def display(self):
        print("Roll No :", self.roll_no)
        print("Name    :", self.name)
        print("Marks   :", self.marks)
        print("Grade   :", self.grade())
        print("-" * 30)


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        roll_no = int(input("Enter Roll Number: "))
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        student = Student(roll_no, name, marks)
        self.students.append(student)
        print("Student added successfully!")

    def view_students(self):
        if len(self.students) == 0:
            print("No students found.")
            return

        for student in self.students:
            student.display()

    def search_student(self):
        roll_no = int(input("Enter Roll Number to search: "))

        for student in self.students:
            if student.roll_no == roll_no:
                student.display()
                return

        print("Student not found.")

    def update_marks(self):
        roll_no = int(input("Enter Roll Number to update marks: "))

        for student in self.students:
            if student.roll_no == roll_no:
                student.marks = float(input("Enter new marks: "))
                print("Marks updated successfully!")
                return

        print("Student not found.")


def main():
    sms = StudentManagementSystem()

    while True:
        print("\n==== STUDENT MANAGEMENT SYSTEM ====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            sms.add_student()
        elif choice == "2":
            sms.view_students()
        elif choice == "3":
            sms.search_student()
        elif choice == "4":
            sms.update_marks()
        elif choice == "5":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice. Try again.")


main()
