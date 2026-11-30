"""Student Management System (In-Memory Storage)

A CLI application to manage student records in memory during the runtime session.
Supports viewing, adding, searching, updating, and removing student details.
"""

import json
import random

# In-memory storage for initial student records
students = [
    {"id": 101, "name": "Randy", "age": 12, "marks": 85.0},
    {"id": 102, "name": "John", "age": 13, "marks": 90.0},
    {"id": 103, "name": "Ranjit", "age": 12, "marks": 78.0},
]


def view_students():
    """Display all student records formatted as clean JSON."""
    if not students:
        print("\nNo student records available.\n")
        return
    print("\n--- Student Records (In-Memory) ---")
    print(json.dumps(students, indent=4))


def add_student():
    """Prompt user for details, validate inputs, and append a new student record."""
    print("\n--- Add New Student ---")
    student_name = input("Enter student name: ").strip()
    if not student_name:
        print("Student name cannot be empty.")
        return

    # Parse and validate age
    try:
        student_age = int(input("Enter student age: ").strip())
        if student_age <= 0:
            print("Age must be a positive integer.")
            return
    except ValueError:
        print("Invalid input for age. Must be a valid integer.")
        return

    # Parse and validate marks
    try:
        student_marks = float(input("Enter student marks: ").strip())
        if not (0 <= student_marks <= 100):
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input for marks. Must be a valid number.")
        return

    # Generate a unique 3-digit ID
    existing_ids = {student["id"] for student in students}
    new_id = random.randint(100, 999)
    while new_id in existing_ids:
        new_id = random.randint(100, 999)

    new_student = {
        "id": new_id,
        "name": student_name,
        "age": student_age,
        "marks": student_marks,
    }

    students.append(new_student)
    print(f"\nStudent '{student_name}' (ID: {new_id}) added successfully!")
    view_students()


def search_student():
    """Search and display students by ID or case-insensitive name matching."""
    print("\n--- Search Student ---")
    search_query = input("Enter student ID or name to search: ").strip()
    if not search_query:
        print("Search query cannot be empty.")
        return

    # Match by ID or substring in student name
    found_students = [
        student
        for student in students
        if str(student["id"]) == search_query
        or search_query.lower() in student["name"].lower()
    ]

    if found_students:
        print(f"\n--- Search Results for '{search_query}' ({len(found_students)} found) ---")
        print(json.dumps(found_students, indent=4))
    else:
        print(f"No student found with query: '{search_query}'")


def update_student():
    """Update existing student details (name, age, marks) by ID or exact name."""
    print("\n--- Update Student ---")
    identifier = input("Enter student ID or exact name to update: ").strip()
    if not identifier:
        print("Input cannot be empty.")
        return

    target_student = None
    for student in students:
        if str(student["id"]) == identifier or student["name"].lower() == identifier.lower():
            target_student = student
            break

    if not target_student:
        print(f"No student found matching '{identifier}'.")
        return

    print(f"\nTarget Student Found:\n{json.dumps(target_student, indent=4)}")
    print("Leave blank if you do not want to change a value.")

    new_name = input(f"Enter new name [{target_student['name']}]: ").strip()
    if new_name:
        target_student["name"] = new_name

    new_age = input(f"Enter new age [{target_student['age']}]: ").strip()
    if new_age:
        try:
            age_val = int(new_age)
            if age_val > 0:
                target_student["age"] = age_val
            else:
                print("Age must be positive. Keeping previous age.")
        except ValueError:
            print("Invalid integer for age. Keeping previous age.")

    new_marks = input(f"Enter new marks [{target_student['marks']}]: ").strip()
    if new_marks:
        try:
            marks_val = float(new_marks)
            if 0 <= marks_val <= 100:
                target_student["marks"] = marks_val
            else:
                print("Marks must be between 0 and 100. Keeping previous marks.")
        except ValueError:
            print("Invalid number for marks. Keeping previous marks.")

    print("\nStudent record updated successfully!")
    print(json.dumps(target_student, indent=4))


def remove_student():
    """Remove student record(s) matching by ID or case-insensitive name."""
    print("\n--- Remove Student ---")
    identifier = input("Enter student ID or name to remove: ").strip()
    if not identifier:
        print("Input cannot be empty.")
        return

    initial_count = len(students)
    students[:] = [
        student
        for student in students
        if str(student["id"]) != identifier and student["name"].lower() != identifier.lower()
    ]

    removed_count = initial_count - len(students)
    if removed_count > 0:
        print(f"Successfully removed {removed_count} student record(s) matching '{identifier}'.")
    else:
        print(f"No student found matching '{identifier}'.")


def main():
    """Main program loop and menu navigation."""
    print("Welcome to the Student Management System (In-Memory)")

    while True:
        print("""
Please select one of the following options:
1. View All Students
2. Add Student
3. Search Student
4. Update Student
5. Remove Student
6. Exit
""")
        user_choice = input("Enter your choice (1-6): ").strip()

        match user_choice:
            case "1":
                view_students()
            case "2":
                add_student()
            case "3":
                search_student()
            case "4":
                update_student()
            case "5":
                remove_student()
            case "6":
                print("Exiting Student Management System. Goodbye!")
                break
            case _:
                print("Invalid choice. Please select an option from 1 to 6.")


if __name__ == "__main__":
    main()
