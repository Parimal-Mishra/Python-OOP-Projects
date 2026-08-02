# Employees System Project

A simple Python CLI application for managing employee records using object-oriented programming.

## What this project does

This project lets you add, list, delete, and update employees from a command-line menu using unique alphanumeric employee IDs. It stores employee data in memory while the program runs and demonstrates how classes can work together to handle data and user interactions.

## How it works

- `Main.py` starts the application by creating and running a `FrontendManager` instance.
- `FrontendManager.py` shows a cleaner menu and validates user choices.
- `EmployeesManager.py` manages the in-memory employee list, including unique ID generation, listing, deletion by ID, and salary updates by ID.
- `Employee.py` defines the employee object with `id`, `name`, `age`, and `salary`.
- `utility.py` validates numeric entries and generates unique alphanumeric IDs.

## OOP Concepts Used

- Encapsulation: `Employee.py` stores employee data in a single `Employee` object and hides ID generation details inside `EmployeesManager.py`.
- Abstraction: `FrontendManager.py` provides menu-based interactions while `EmployeesManager.py` handles the business logic.
- Inheritance: Not used explicitly in this project; the structure relies on composition between classes.
- Polymorphism: The project uses Python method overriding implicitly through object string representations (`__str__`) for formatted output.
- Classes and objects: `Employee`, `EmployeesManager`, and `FrontendManager` are classes, and each employee record is an object instance of `Employee`.

## Features

- Add a new employee with a unique alphanumeric ID.
- List all employees with formatted output.
- Delete an employee using the unique ID.
- Update an employee's salary using the unique employee ID.
- Exit the program cleanly.

## Project files

- `Main.py`: Application entry point.
- `FrontendManager.py`: Menu logic and user interaction.
- `EmployeesManager.py`: Employee list management and ID-based actions.
- `Employee.py`: Employee data model.
- `utility.py`: Input validation and ID generation.

## Usage

Run the application with:

```bash
python Main.py
```

Then use the numbered menu to add, view, delete, and update employees.

## Notes

- Employee IDs are generated automatically and are unique for each employee record.
- Employee records are not saved to a file or database; they exist only while the program is running.
- `EmployeesManager.delete_employee_by_id()` removes an employee by their unique ID.
- Input validation is handled with `input_is_valid()` for numeric values.
