class Employee:
    """
    Simple Employee class to store basic employee details.

    Attributes
    ----------
    name : str
        Full name of the employee.
    age : int
        Age of the employee.
    department : str
        Department where the employee works.
    salary : float
        Annual salary of the employee.
    """

    def __init__(self, name: str, age: int, department: str, salary: float):
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary

    def __repr__(self) -> str:
        return (
            f"Employee(name={self.name!r}, age={self.age}, "
            f"department={self.department!r}, salary={self.salary})"
        )

    def __str__(self) -> str:
        """Return a nicely formatted string representation of the employee."""
        return (
            "Employee Information:\n"
            f"Name: {self.name}\n"
            f"Age: {self.age}\n"
            f"Department: {self.department}\n"
            f"Salary: ${self.salary:,.2f}"
        )


def display_employee_info(employee: Employee) -> None:
    """
    Print the details of an Employee instance.

    Parameters
    ----------
    employee : Employee
        The employee whose information should be displayed.
    """
    print(str(employee))


if __name__ == "__main__":
    # Example usage
    demo_employee = Employee(name="Alice Johnson", age=30, department="Engineering", salary=85000.0)
    display_employee_info(demo_employee)