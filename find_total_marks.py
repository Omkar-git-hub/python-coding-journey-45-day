def find_total_marks(marks):
    """
    Calculate the total marks from a list of marks.

    Args:
        marks (list): A list of numerical marks.

    Returns:
        int/float: The sum of all marks in the list.
    """
    return sum(marks)

if __name__ == "__main__":
    sample_marks = [85, 90, 78, 92, 88]
    total = find_total_marks(sample_marks)
    print(f"Total Marks: {total}")