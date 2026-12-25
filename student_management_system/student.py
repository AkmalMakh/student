from typing import Dict, Any


class Student:

    def __init__(self, name: str, grades: Dict[str, int]):
        """Initialize a student with a name and their grades."""
        self.name = name
        self.grades = grades.copy()

    def add_grade(self, subject: str, grade: int) -> None:
        """Add or update a grade for a specific subject."""
        self.grades[subject] = grade

    def get_average_grade(self) -> float:
        """Calculate the average grade for the student."""
        if not self.grades:
            return 0

        return sum(self.grades.values()) / len(self.grades)

    @staticmethod
    def to_dict(self) -> Dict[str, Any]:
        """Convert the Student instance to a dictionary."""
        return {"name": self.name, "grades": self.grades.copy()}

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Student":
        """Create a Student instance from a dictionary."""
        return Student(data["name"], data["grades"])
