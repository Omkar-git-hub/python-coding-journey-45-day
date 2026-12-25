class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    def update_salary(self, new_salary):
        if new_salary < 0:
            raise ValueError("Salary cannot be negative")
        self.salary = new_salary

    def get_annual_salary(self):
        return self.salary * 12

    def __str__(self):
        return f"Employee(name='{self.name}', position='{self.position}', salary={self.salary})"

    def __repr__(self):
        return f"Employee(name='{self.name}', position='{self.position}', salary={self.salary})"