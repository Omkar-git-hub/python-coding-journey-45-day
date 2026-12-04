"""
Student Management Module

This module provides simple functions to manage student details
using a dictionary where the key is the student's name and the
value is a dictionary containing the student's attributes.
"""

from __future__ import annotations
from typing import Dict, Any, List


def create_student(name: str, age: int, grade: str) -> Dict[str, Any]:
    """
    Create a student record.

    Parameters
    ----------
    name : str
        The student's name.
    age : int
        The student's age.
    grade : str
        The student's grade.

    Returns
    -------
    dict
        A dictionary representing the student.
    """
    return {"name": name, "age": age, "grade": grade}


def add_student_details(
    students: Dict[str, Dict[str, Any]],
    student: Dict[str, Any],
) -> Dict[str, Dict[str, Any]]:
    """
    Add a student to the students dictionary.

    Parameters
    ----------
    students : dict
        The dictionary of existing students.
    student : dict
        The student record to add. Must contain a 'name' key.

    Returns
    -------
    dict
        The updated students dictionary.

    Raises
    ------
    ValueError
        If a student with the same name already exists.
    KeyError
        If the student record does not contain a 'name' key.
    """
    if "name" not in student:
        raise KeyError("Student record must contain a 'name' key.")
    name = student["name"]
    if name in students:
        raise ValueError(f"Student '{name}' already exists.")
    students[name] = student
    return students


def get_student_details(
    students: Dict[str, Dict[str, Any]], name: str
) -> Dict[str, Any] | None:
    """
    Retrieve a student's details by name.

    Parameters
    ----------
    students : dict
        The dictionary of existing students.
    name : str
        The name of the student to retrieve.

    Returns
    -------
    dict or None
        The student's record if found, otherwise None.
    """
    return students.get(name)


def remove_student_details(
    students: Dict[str, Dict[str, Any]], name: str
) -> Dict[str, Dict[str, Any]]:
    """
    Remove a student from the dictionary.

    Parameters
    ----------
    students : dict
        The dictionary of existing students.
    name : str
        The name of the student to remove.

    Returns
    -------
    dict
        The updated students dictionary.
    """
    students.pop(name, None)
    return students


def list_students(students: Dict[str, Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Return a list of all student records.

    Parameters
    ----------
    students : dict
        The dictionary of existing students.

    Returns
    -------
    list
        A list of student records.
    """
    return list(students.values())