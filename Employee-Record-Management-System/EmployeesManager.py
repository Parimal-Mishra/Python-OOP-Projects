from utility import generate_id, input_is_valid
from Employee import Employee


class EmployeesManager:
    def __init__(self):
        self.employees = []

    def _generate_unique_id(self):
        while True:
            employee_id = generate_id()
            if not any(emp.id == employee_id for emp in self.employees):
                return employee_id

    def add_employee(self):
        print('\nEnter employee data:')
        name = input('  Name: ').strip()
        age = input_is_valid('  Age: ')
        salary = input_is_valid('  Salary: ')
        employee_id = self._generate_unique_id()
        self.employees.append(Employee(employee_id, name, age, salary))
        print(f"\nEmployee '{name}' added with ID {employee_id}.\n")

    def list_employee(self):
        if not self.employees:
            print('\nEmployee list is empty.\n')
            return

        print('\nCurrent employee records:')
        print('--------------------------------------------------')
        for emp in self.employees:
            print(emp)
            print('--------------------------------------------------')

    def delete_employee_by_id(self, employee_id):
        emp = self.find_employee_by_id(employee_id)
        if emp is None:
            print(f"\nError: No employee found with ID {employee_id}.\n")
            return

        self.employees = [existing for existing in self.employees if existing.id != employee_id]
        print(f"\nDeleted employee {emp.name} (ID: {emp.id}).\n")

    def find_employee_by_id(self, employee_id):
        for emp in self.employees:
            if emp.id == employee_id:
                return emp
        return None

    def update_salary_by_id(self, employee_id, salary):
        emp = self.find_employee_by_id(employee_id)
        if emp is None:
            print(f"\nError: No employee found with ID {employee_id}.\n")
            return

        emp.salary = salary
        print(f"\nSalary updated for {emp.name} (ID: {emp.id}).\n")
