from EmployeesManager import EmployeesManager
from utility import input_is_valid


class FrontendManager:
    def __init__(self):
        self.employees_manager = EmployeesManager()

    def print_menu(self):
        print('\nProgram Options:')
        messages = [
            '1) Add a new employee',
            '2) List all employees',
            '3) Delete an employee by ID',
            '4) Update salary by employee ID',
            '5) Exit the program'
        ]
        print('\n'.join(messages))
        msg = f'Enter your choice (1-{len(messages)}): '
        return input_is_valid(msg, 1, len(messages))

    def run(self):
        while True:
            choice = self.print_menu()

            if choice == 1:
                self.employees_manager.add_employee()
            elif choice == 2:
                self.employees_manager.list_employee()
            elif choice == 3:
                employee_id = input('\nEnter the employee ID to delete: ').strip().upper()
                self.employees_manager.delete_employee_by_id(employee_id)
            elif choice == 4:
                employee_id = input('\nEnter employee ID: ').strip().upper()
                salary = input_is_valid('Enter the new salary: ')
                self.employees_manager.update_salary_by_id(employee_id, salary)
            else:
                print('\nExiting the program. Goodbye!\n')
                break
