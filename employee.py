"""
Employee module.

Provides a simple `Employee` data class and utility functions to create
and retrieve employee details. This module is intentionally lightweight
and does not depend on any external packages.

Typical usage:

    >>> from employee import create_employee, get_employee_details
    >>> emp = create_employee("Alice", 30, "Engineering", 85000.0)
    >>> details = get_employee_details(emp)
    >>> details["name"]
    'Alice'
"""

from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Dict


@dataclass
class Employee:
    """
    Represents an employee with basic personal and job related information.

    Attributes
    ----------
    name : str
        Full name of the employee.
    age : int
        Age of the employee in years. Must be a non‑negative integer.
    department : str
        Department where the employee works.
    salary : float
        Annual salary in USD. Must be a non‑negative number.
    """
    name: str
    age: int
    department: str
    salary: float

    def __post_init__(self) -> None:
        # Basic validation to keep the object in a consistent state.
        if not isinstance(self.name, str) or not self.name:
            raise ValueError("Employee name must be a non‑empty string.")
        if not isinstance(self.age, int) or self.age < 0:
            raise ValueError("Employee age must be a non‑negative integer.")
        if not isinstance(self.department, str) or not self.department:
            raise ValueError("Employee department must be a non‑empty string.")
        if not isinstance(self.salary, (int, float)) or self.salary < 0:
            raise ValueError("Employee salary must be a non‑negative number.")

    def to_dict(self) -> Dict[str, object]:
        """
        Return a dictionary representation of the employee.

        Returns
        -------
        dict
            Keys correspond to the dataclass fields.
        """
        return asdict(self)

    def __str__(self) -> str:
        return (
            f"Employee(name={self.name!r}, age={self.age}, "
            f"department={self.department!r}, salary={self.salary:.2f})"
        )


def create_employee(name: str, age: int, department: str, salary: float) -> Employee:
    """
    Factory function to create an :class:`Employee` instance.

    Parameters
    ----------
    name : str
        Full name of the employee.
    age : int
        Age of the employee.
    department : str
        Department name.
    salary : float
        Annual salary.

    Returns
    -------
    Employee
        A new ``Employee`` object with the supplied data.
    """
    return Employee(name=name, age=age, department=department, salary=salary)


def get_employee_details(employee: Employee) -> Dict[str, object]:
    """
    Retrieve a dictionary containing the employee's details.

    This is a thin wrapper around :meth:`Employee.to_dict` and exists for
    backward compatibility with earlier procedural code that expected a
    function returning a plain ``dict``.

    Parameters
    ----------
    employee : Employee
        The employee instance whose details are required.

    Returns
    -------
    dict
        Mapping of attribute names to their values.
    """
    if not isinstance(employee, Employee):
        raise TypeError("Expected an Employee instance.")
    return employee.to_dict()