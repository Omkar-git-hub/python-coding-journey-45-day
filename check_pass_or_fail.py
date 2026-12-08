def check_pass_or_fail(marks, threshold=40):
    """
    Determine if a student has passed or failed based on marks.

    Parameters:
    marks (int or float): The marks obtained by the student.
    threshold (int or float, optional): The minimum marks required to pass. Defaults to 40.

    Returns:
    str: "Pass" if marks >= threshold, otherwise "Fail".
    """
    return "Pass" if marks >= threshold else "Fail"


if __name__ == "__main__":
    try:
        marks_input = float(input("Enter marks obtained: "))
        result = check_pass_or_fail(marks_input)
        print(f"Result: {result}")
    except ValueError:
        print("Invalid input. Please enter a numeric value.")