import textwrap

class Employee:
    def __init__(self, employee_id, name, age, salary):
        self.id = employee_id
        self.name = name
        self.age = age
        self.salary = salary

    def __str__(self):
        return textwrap.dedent(
            f"""
            ID: {self.id}
            Name: {self.name}
            Age: {self.age}
            Salary: {self.salary}
            """
        ).strip()

    def __repr__(self):
        return f"Employee(id={self.id}, name={self.name}, age={self.age}, salary={self.salary})"
