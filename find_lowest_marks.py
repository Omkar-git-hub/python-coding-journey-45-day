def find_lowest_marks(marks_list):
    """
    Find the lowest marks from a list of marks.
    
    Args:
        marks_list: A list of numerical marks.
        
    Returns:
        The lowest mark in the list, or None if the list is empty.
    """
    if not marks_list:
        return None
    return min(marks_list)

if __name__ == "__main__":
    # Example usage
    student_marks = [85, 92, 78, 95, 88, 76, 91]
    lowest = find_lowest_marks(student_marks)
    print(f"Student Marks: {student_marks}")
    print(f"Lowest Marks: {lowest}")