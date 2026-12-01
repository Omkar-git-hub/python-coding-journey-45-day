class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def __str__(self):
        return f"Student(name='{self.name}', age={self.age}, grade='{self.grade}')"


def store_object_data_in_list():
    """
    Demonstrates storing object data in a list.
    Creates multiple Student objects and stores them in a list.
    """
    # Create a list to store student objects
    students = []

    # Create student objects and add them to the list
    student1 = Student("Alice", 20, "A")
    student2 = Student("Bob", 22, "B")
    student3 = Student("Charlie", 21, "A+")

    students.append(student1)
    students.append(student2)
    students.append(student3)

    # Display the list of student objects
    print("List of Student Objects:")
    for student in students:
        print(student)

    # Access specific object data from the list
    print(f"\nFirst student's name: {students[0].name}")
    print(f"Second student's age: {students[1].age}")
    print(f"Third student's grade: {students[2].grade}")

    # Calculate average age of all students
    total_age = sum(student.age for student in students)
    average_age = total_age / len(students)
    print(f"\nAverage age of students: {average_age:.2f}")

    # Find the student with the highest grade
    top_student = max(students, key=lambda s: s.grade)
    print(f"Top student: {top_student.name} with grade {top_student.grade}")

    return students


if __name__ == "__main__":
    store_object_data_in_list()