import json
import random
from typing import Dict, Any, List

# fix random seed for reproducibility
random.seed(0)

def generate_sample_data() -> Dict[str, Dict[str, Any]]:
    """
    Generate a sample dictionary of students with a random number of subjects and grades.

    Returns:
        dict: A dictionary with student names as keys, each containing their grades.
    """
    student_names = ["Alice","Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Hannah"]
    subjects = ["Math", "English", "Science", "History", "Art"]
    students = {}

    for name in student_names:
        number_of_subjects = random.randint(2, len(subjects))  # Random number of subjects
        selected_subjects = random.sample(subjects, number_of_subjects)
        grades = {subject: random.randint(50, 100) for subject in selected_subjects}
        students[name] = grades

    return students

# Generate and print the sample data to verify
students = generate_sample_data()
data = json.dumps(students, indent=4)
# print(json.dumps(students, indent=2))
with open("students.json", 'w', encoding='utf-8') as file:
    file.write(data)