"""Student Management System

A CLI application to manage student records including viewing,
adding, searching, and removing student details.
"""

import json
import random

# In-memory storage for student records
students = [
    {"id": 1, "name": "Randy", "age": 12, "marks": 85},
    {"id": 2, "name": "John", "age": 13, "marks": 90},
    {"id": 3, "name": "Ranjit", "age": 12, "marks": 78},
]


def view_students():
    """Display all student records formatted as JSON."""
    if not students:
        print("\nNo student records available.\n")
        return
    print("\n--- Student Records ---")
    print(json.dumps(students, indent=4))


def add_student():
    """Prompt user for details and add a new student to the records."""
    print("\n--- Add New Student ---")
    student_name = input("Enter student name: ").strip()

    # Parse and validate age
    try:
        student_age = int(input("Enter student age: "))
    except ValueError:
        print("Invalid input for age. Must be a valid integer.")
        return

    # Parse and validate marks
    try:
        student_marks = float(input("Enter student marks: "))
    except ValueError:
        print("Invalid input for marks. Must be a valid number.")
        return

    # Build new student record with a random 3-digit ID
    new_student = {
        "id": random.randint(100, 999),
        "name": student_name,
        "age": student_age,
        "marks": student_marks,
    }

    students.append(new_student)
    print("\nStudent added successfully!")
    view_students()


def search_student():
    """Search and display students whose names match the search query."""
    search_query = input("Enter the name of the student to search: ").strip()

    # Case-insensitive substring search
    found_students = [
        student
        for student in students
        if search_query.lower() in student["name"].lower()
    ]

    if found_students:
        print(f"\n--- Search Results for '{search_query}' ---")
        print(json.dumps(found_students, indent=4))
    else:
        print(f"No student found with name: '{search_query}'")


def remove_student():
    """Remove a student by exact name match (case-insensitive)."""
    target_name = input("Enter the name of the student to remove: ").strip()

    # Find matching students
    to_remove = [
        student
        for student in students
        if student["name"].lower() == target_name.lower()
    ]

    if to_remove:
        for student in to_remove:
            students.remove(student)
        print(f"Student '{target_name}' removed successfully!")
    else:
        print(f"No student found with name: '{target_name}'")


def main():
    """Main program loop and menu navigation."""
    print("Welcome to the Student Management System\n")

    while True:
        print("""
Please select one of the following options:
1. View All Students
2. Add Student
3. Search Student
4. Remove Student
5. Exit
""")
        user_choice = input("Enter your choice: ").strip()

        match user_choice:
            case "1":
                view_students()
            case "2":
                add_student()
            case "3":
                search_student()
            case "4":
                remove_student()
            case "5":
                print("Exiting Student Management System. Goodbye!")
                break
            case _:
                print("Invalid choice. Please select an option from 1 to 5.")


if __name__ == "__main__":
    main()
