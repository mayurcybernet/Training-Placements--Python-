
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()
            print()

    def search_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                student.display()
                return True
        return False

    def delete_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                self.studentsList.remove(student)
                return True
        return False


def main():
    system = StudentManagementSystem()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter Name: ")
            roll_no = int(input("Enter Roll Number: "))
            marks = float(input("Enter Marks: "))

            if system.add_student(name, roll_no, marks):
                print("Student added successfully.")

        elif choice == "2":
            system.display_students()

        elif choice == "3":
            roll_no = int(input("Enter Roll Number to search: "))

            if not system.search_student(roll_no):
                print("Student not found.")

        elif choice == "4":
            roll_no = int(input("Enter Roll Number to delete: "))

            if system.delete_student(roll_no):
                print("Student deleted successfully.")
            else:
                print("Student not found.")

        elif choice == "5":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
