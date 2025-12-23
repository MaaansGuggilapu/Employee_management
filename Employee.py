class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary


class EmployeeManagement:
    def __init__(self):
        self.employees = []

    def add_employee(self):
        name = input("Enter name: ")
        emp_id = input("Enter employee ID: ")
        salary = input("Enter salary: ")
        emp = Employee(name, emp_id, salary)
        self.employees.append(emp)
        print("Employee added")

    def view_employees(self):
        if len(self.employees) == 0:
            print("No employees found")
        else:
            print("Employee List:")
            i = 1
            for emp in self.employees:
                print(i, emp.name, emp.emp_id, emp.salary)
                i += 1

manager = EmployeeManagement()
while True:
    print("EMPLOYEE MANAGEMENT")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        manager.add_employee()
    elif choice == "2":
        manager.view_employees()
    elif choice == "3":
        print("Exited")
        break
    else:
        print("Invalid choice")

