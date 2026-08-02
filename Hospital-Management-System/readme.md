# Hospital Patient Queue Management System

A simple Python CLI application for managing patient queues in hospital specializations using object-oriented programming.

## What this project does

This project lets you add patients, list queued patients, call the next patient, and remove patients from a specialization queue. It stores patient queue data in memory while the program runs and demonstrates how classes can work together to handle patient records and user interactions.

## How it works

- `main.py` starts the application by creating and running an `OperationsManager` instance.
- `operations_manager.py` provides the command-line menu and handles user actions.
- `specialization.py` manages each specialization queue with prioritized patient ordering.
- `patient.py` defines the patient object with `name` and `status`.
- `utility.py` validates numeric input and can seed demo queue data.

## OOP Concepts Used

- Encapsulation: `Patient` stores patient data in a single object, and `Specialization` encapsulates queue operations.
- Abstraction: `OperationsManager` separates user interaction from queue management logic.
- Inheritance: Not used explicitly in this project; the design relies on composition between classes.
- Polymorphism: The project uses object string representations (`__str__`) for formatted specialization output.
- Classes and objects: `Patient`, `Specialization`, `OperationsManager`, and helper functions work together to model the system.

## Features

- Add a new patient to a specialization with a status value.
- List all specializations and their queued patients.
- Call the next patient from a specialization queue.
- Remove a patient by name from a specialization.
- Exit the program cleanly.

## Project files

- `main.py`: Application entry point.
- `operations_manager.py`: Menu logic and user interaction.
- `specialization.py`: Specialization queue management.
- `patient.py`: Patient data model.
- `utility.py`: Input validation and demo data generation.

## Usage

Run the application with:

```bash
python main.py
```

Then use the numbered menu to add patients, list queues, call the next patient, or remove a patient.

## Notes

- Status values are displayed as `Stable`, `Priority`, or `Critical`.
- Patient records exist only while the program is running; there is no file or database storage.
- `utility.py` can seed sample queue data for demo purposes.
- Input validation is handled by `input_is_valid()` for menu and numeric entries.

