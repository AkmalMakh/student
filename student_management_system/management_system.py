# student_management_system/management_system.py

import json
from typing import Dict
from student import Student


class StudentManagementSystem:

    def __init__(self):
        """Initialize the system with an empty dictionary of students."""
        self.students: Dict[str, Student] = {}

    def add_student(self, name: str, grades: Dict[str, int]) -> bool:
        """Add a new student to the system."""

        if name in self.students:
            print("This student already exists")
            return False

        # if not isinstance(grades, dict):
        #     print("Invalid grade format")
        #     return False

        self.students[name] = Student(name, grades)
        print("Student added successfully")
        return True

    def update_grade(self, name: str, subject: str, grade: int) -> bool:
        """Update a specific student's grade for a given subject."""

        if name not in self.students:
            print("Student not found")
            return False

        student = self.students[name]
        if subject not in student.grades:
            print("Subject not found")
            return False

        student.add_grade(subject, grade)

        print("Grade updated successfully")
        return True

    def delete_student(self, name: str) -> bool:
        """Delete a student from the system."""

        if name not in self.students:
            print("Student not found")
            return False

        self.students.pop(name)

        print("Student deleted successfully")
        return True

    def display_records(self) -> None:
        """Display student records and average grades."""
        print("Student records with their grades")

        for name, student in self.students.items():
            print(f"\nStudent: {name}")
            for subject, grade in student.grades.items():
                print(f"{subject}: {grade}")
                
            average = student.get_average_grade()
            print(f"{name}'s average is {average}")

    def save_to_file(self, filename: str = "students.json") -> bool:
        """Save all students to a JSON file."""
        data = {}
        for name, student in self.students.items():
            data[name] = student.to_dict()["grades"]

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully")
        return True

    def load_from_file(self, filename: str = "students.json") -> bool:
        """Load student data from a JSON file."""

        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            print("File does not exist")
            return False

        students = {}
        for name, grades in data.items():
            students[name] = Student.from_dict({"name": name, "grades": grades})

        self.students = students
        print("Data loaded successfully")
        return True
