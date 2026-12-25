class Employee:
    """
    A simple Employee class to represent an employee in a company.

    Attributes
    ----------
    name : str
        The full name of the employee.
    employee_id : int
        Unique identifier for the employee.
    department : str
        The department where the employee works.
    _salary : float
        The monthly salary of the employee. Stored as a protected attribute.

    Methods
    -------
    give_raise(percent: float) -> None
        Increases the employee's salary by the given percentage.
    annual_salary() -> float
        Returns the annual salary based on the current monthly salary.
    __str__() -> str
        Returns a human-readable string representation of the employee.
    __repr__() -> str
        Returns an unambiguous string representation of the employee.
    """

    def __init__(self, name: str, employee_id: int, department: str, salary: float):
        self.name = name
        self.employee_id = employee_id
        self.department = department
        self._salary = float(salary)

    @property
    def salary(self) -> float:
        """Get the current monthly salary."""
        return self._salary

    @salary.setter
    def salary(self, value: float) -> None:
        """Set a new monthly salary."""
        if value < 0:
            raise ValueError("Salary cannot be negative.")
        self._salary = float(value)

    def give_raise(self, percent: float) -> None:
        """
        Increase the employee's salary by a given percentage.

        Parameters
        ----------
        percent : float
            The percentage increase (e.g., 5 for 5%).
        """
        if percent < 0:
            raise ValueError("Raise percentage cannot be negative.")
        self._salary *= (1 + percent / 100)

    def annual_salary(self) -> float:
        """Return the annual salary based on the current monthly salary."""
        return self._salary * 12

    def __str__(self) -> str:
        return (
            f"Employee(name={self.name!r}, "
            f"id={self.employee_id}, "
            f"department={self.department!r}, "
            f"salary=${self._salary:,.2f}/month)"
        )

    def __repr__(self) -> str:
        return (
            f"Employee(name={self.name!r}, "
            f"employee_id={self.employee_id}, "
            f"department={self.department!r}, "
            f"salary={self._salary!r})"
        )

# Example usage (uncomment to test manually)
# if __name__ == "__main__":
#     emp = Employee("Alice Smith", 101, "Engineering", 5000)
#     print(emp)
#     emp.give_raise(10)
#     print(f"Annual salary: ${emp.annual_salary():,.2f}")