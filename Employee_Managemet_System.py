
class Employee:
    def __init__(self, emp_id, name, salary, department):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.department = department

    def display(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)


class EmployeeManagementSystem:
    def __init__(self):
        self.employee_list = []

    # Add Employee
    def add_employee(self):
        emp_id = input("Enter Employee ID: ")

        # Check duplicate ID
        for employee in self.employee_list:
            if employee.emp_id == emp_id:
                print("Employee ID already exists!")
                return

        name = input("Enter Employee Name: ")
        salary = float(input("Enter Salary: "))
        department = input("Enter Department: ")

        employee = Employee(emp_id, name, salary, department)
        self.employee_list.append(employee)

        print("Employee added successfully!")

    # Display Employees
    def display_employees(self):
        if len(self.employee_list) == 0:
            print("No employees found!")
        else:
            print("\n===== EMPLOYEE DETAILS =====")
            for employee in self.employee_list:
                employee.display()

    # Search Employee
    def search_employee(self):
        emp_id = input("Enter Employee ID to search: ")

        for employee in self.employee_list:
            if employee.emp_id == emp_id:
                print("Employee Found!")
                employee.display()
                return

        print("Employee not found!")

    # Update Employee Salary
    def update_salary(self):
        emp_id = input("Enter Employee ID: ")

        for employee in self.employee_list:
            if employee.emp_id == emp_id:
                new_salary = float(input("Enter New Salary: "))
                employee.salary = new_salary
                print("Salary updated successfully!")
                return

        print("Employee not found!")

    # Delete Employee
    def delete_employee(self):
        emp_id = input("Enter Employee ID to delete: ")

        for employee in self.employee_list:
            if employee.emp_id == emp_id:
                self.employee_list.remove(employee)
                print("Employee deleted successfully!")
                return

        print("Employee not found!")


# Main Program
system = EmployeeManagementSystem()

while True:
    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Search Employee")
    print("4. Update Employee Salary")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        system.add_employee()

    elif choice == "2":
        system.display_employees()

    elif choice == "3":
        system.search_employee()

    elif choice == "4":
        system.update_salary()

    elif choice == "5":
        system.delete_employee()

    elif choice == "6":
        print("Thank you for using Employee Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
