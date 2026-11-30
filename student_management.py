<code>
"""
Student Management Module

This module provides two classes:

1. :class:`Student` – Represents an individual student with a name, age, and a list of grades.
2. :class:`StudentManagement` – Manages a collection of :class:`Student` objects, providing
   methods to add, remove, retrieve, and analyze students.

The implementation follows the style of the existing project:
* Simple, self‑contained classes.
* No external dependencies.
* Clear docstrings and type hints.
* Basic error handling for common misuse.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Student:
    """
    Represents a student with a name, age, and a list of grades.

    Attributes
    ----------
    name : str
        The student's name.
    age : int
        The student's age.
    grades : List[float]
        A list of numeric grades. Defaults to an empty list.
    """
    name: str
    age: int
    grades: List[float] = field(default_factory=list)

    def add_grade(self, grade: float) -> None:
        """
        Add a grade to the student's record.

        Parameters
        ----------
        grade : float
            The grade to add. Must be between 0 and 100 inclusive.

        Raises
        ------
        ValueError
            If the grade is outside the valid range.
        """
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.grades.append(grade)

    def average_grade(self) -> float:
        """
        Calculate the average of the student's grades.

        Returns
        -------
        float
            The average grade, or 0.0 if the student has no grades.
        """
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def is_pass(self, threshold: float = 60.0) -> bool:
        """
        Determine if the student has passed based on the average grade.

        Parameters
        ----------
        threshold : float, optional
            The minimum average required to pass. Defaults to 60.0.

        Returns
        -------
        bool
            ``True`` if the average grade is greater than or equal to the threshold.
        """
        return self.average_grade() >= threshold

    def __repr__(self) -> str:
        return (
            f"Student(name={self.name!r}, age={self.age}, "
            f"grades={self.grades!r})"
        )


class StudentManagement:
    """
    Manages a collection of :class:`Student` objects.

    The collection is stored in a dictionary keyed by student name.
    """

    def __init__(self) -> None:
        self._students: Dict[str, Student] = {}

    def add_student(self, student: Student) -> None:
        """
        Add a new student to the collection.

        Parameters
        ----------
        student : Student
            The student to add.

        Raises
        ------
        ValueError
            If a student with the same name already exists.
        """
        if student.name in self._students:
            raise ValueError(f"Student '{student.name}' already exists.")
        self._students[student.name] = student

    def remove_student(self, name: str) -> None:
        """
        Remove a student by name.

        Parameters
        ----------
        name : str
            The name of the student to remove.

        Raises
        ------
        KeyError
            If no student with the given name exists.
        """
        try:
            del self._students[name]
        except KeyError as exc:
            raise KeyError(f"Student '{name}' not found.") from exc

    def get_student(self, name: str) -> Optional[Student]:
        """
        Retrieve a student by name.

        Parameters
        ----------
        name : str
            The name of the student to retrieve.

        Returns
        -------
        Optional[Student]
            The :class:`Student` instance, or ``None`` if not found.
        """
        return self._students.get(name)

    def list_students(self) -> List[Student]:
        """
        Return a list of all students in the collection.

        Returns
        -------
        List[Student]
            A list of :class:`Student` objects.
        """
        return list(self._students.values())

    def find_top_student(self, threshold: float = 60.0) -> Optional[Student]:
        """
        Find the student with the highest average grade who has passed.

        Parameters
        ----------
        threshold : float, optional
            The minimum average required to consider a student as passed.
            Defaults to 60.0.

        Returns
        -------
        Optional[Student]
            The top student, or ``None`` if no student has passed.
        """
        passed_students = [
            s for s in self._students.values() if s.is_pass(threshold)
        ]
        if not passed_students:
            return None
        return max(passed_students, key=lambda s: s.average_grade())

    def __repr__(self) -> str:
        return f"StudentManagement(students={list(self._students.keys())!r})"
</code>