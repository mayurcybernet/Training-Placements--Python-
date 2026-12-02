
class Company:

    def __init__(self, company_name):
        self.company_name = company_name


class Employee(Company):

    def __init__(self, emp_name, company_name):
        super().__init__(company_name)
        self.emp_name = emp_name

    def info(self):
        print(f"{self.emp_name} works at {self.company_name}")


# Create object
emp = Employee("Sonal", "Google")

emp.info()

