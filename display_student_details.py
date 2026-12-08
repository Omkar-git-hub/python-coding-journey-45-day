class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.grade}")

def main():
    student = Student("Alice", 20, "A")
    print("Student Details:")
    student.display_details()

if __name__ == "__main__":
    main()