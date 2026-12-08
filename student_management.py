"""
Student management utilities.
"""

def update_student_marks(students, name, new_mark):
    """
    Add a new mark to the list of marks for a given student.

    Parameters
    ----------
    students : dict
        Dictionary where keys are student names and values are lists of marks.
    name : str
        The name of the student whose marks are to be updated.
    new_mark : int or float
        The new mark to add to the student's list of marks.

    Returns
    -------
    dict
        The updated students dictionary.

    Raises
    ------
    KeyError
        If the student name does not exist in the dictionary.
    TypeError
        If the student's marks are not stored as a list.
    """
    if name not in students:
        raise KeyError(f"Student '{name}' not found in the records.")
    if not isinstance(students[name], list):
        raise TypeError(f"Marks for student '{name}' should be stored in a list.")
    students[name].append(new_mark)
    return students