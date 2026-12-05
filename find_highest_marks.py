"""
Utility to determine the highest mark(s) from a collection of student marks.

The function accepts a dictionary where keys are student identifiers (e.g., names or IDs)
and values are numeric marks (int or float). It returns a tuple containing:

1. A list of student identifiers that share the highest mark.
2. The highest mark itself (int or float). If the input dictionary is empty,
   the function returns ([], None).

Example
-------
>>> marks = {"Alice": 85, "Bob": 92, "Charlie": 92, "Diana": 78}
>>> find_highest_marks(marks)
(['Bob', 'Charlie'], 92)
"""

from typing import Dict, List, Tuple, Union


def find_highest_marks(
    student_marks: Dict[Union[str, int], Union[int, float]]
) -> Tuple[List[Union[str, int]], Union[int, float, None]]:
    """
    Determine the student(s) with the highest mark.

    Parameters
    ----------
    student_marks : dict
        Mapping of student identifier to their numeric mark.

    Returns
    -------
    tuple
        (list_of_students_with_highest_mark, highest_mark)

        * If ``student_marks`` is empty, returns ([], None).
        * If multiple students share the highest mark, all their identifiers are
          included in the list, preserving the order they appear in the input
          dictionary.

    Raises
    ------
    TypeError
        If ``student_marks`` is not a dictionary or contains non‑numeric marks.
    """
    if not isinstance(student_marks, dict):
        raise TypeError("student_marks must be a dictionary")

    if not student_marks:
        return [], None

    # Validate that all marks are numeric (int or float)
    for key, value in student_marks.items():
        if not isinstance(value, (int, float)):
            raise TypeError(
                f"Mark for student {key!r} must be an int or float, got {type(value)}"
            )

    # Find the maximum mark
    highest_mark = max(student_marks.values())

    # Collect all students that have this mark, preserving insertion order
    highest_students = [
        student for student, mark in student_marks.items() if mark == highest_mark
    ]

    return highest_students, highest_mark