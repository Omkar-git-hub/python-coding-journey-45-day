students = {
    "Alice": {"age": 20, "grade": "A"},
    "Bob": {"age": 22, "grade": "B"},
    "Charlie": {"age": 21, "grade": "A+"},
    "Diana": {"age": 19, "grade": "B+"},
    "Edward": {"age": 23, "grade": "C"}
}

for name, details in students.items():
    print(f"{name}: Age {details['age']}, Grade {details['grade']}")