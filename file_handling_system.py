"""Student Management System (File-Based / Persistent Storage)

This module provides a class-based implementation for managing student records
persisted in a JSON file (`student.json`). It supports Create, Read, Update,
Search, and Delete (CRUD) operations along with an interactive CLI menu.
"""

import json
import os
import random


class StudentManager:
    """Manages student records stored in a JSON file.

    Provides methods to load, view, add, search, update, and remove student
    records, persisting all changes to a specified JSON file.

    Attributes:
        file_name (str): Path to the JSON file where records are saved.
    """

    def __init__(self, file_name: str = "student.json"):
        """Initialize the StudentManager with a storage file.

        Args:
            file_name (str): Name or path of the JSON file. Defaults to "student.json".
        """
        self.file_name = file_name
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Create the JSON file initialized with an empty list if it does not exist."""
        if not os.path.exists(self.file_name):
            try:
                with open(self.file_name, "w", encoding="utf-8") as f:
                    json.dump([], f, indent=4)
            except OSError as error:
                print(f"Error creating file '{self.file_name}': {error}")

    def load_students(self) -> list:
        """Read and return all student records from the JSON file.

        Returns:
            list: List of student record dictionaries, or an empty list on error.
        """
        if not os.path.exists(self.file_name):
            return []

        try:
            with open(self.file_name, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except json.JSONDecodeError:
            print(f"Warning: '{self.file_name}' contains invalid JSON. Initializing with empty list.")
            return []
        except OSError as error:
            print(f"Error reading '{self.file_name}': {error}")
            return []

    def save_students(self, students: list) -> bool:
        """Save student records to the JSON file.

        Args:
            students (list): List of student record dictionaries to write.

        Returns:
            bool: True if save succeeded, False otherwise.
        """
        try:
            with open(self.file_name, "w", encoding="utf-8") as f:
                json.dump(students, f, indent=4)
            return True
        except OSError as error:
            print(f"Error saving to '{self.file_name}': {error}")
            return False

    def view_students(self) -> list:
        """Display and return all student records from the file.

        Returns:
            list: All student records.
        """
        students = self.load_students()
        if not students:
            print("\nNo student records available.\n")
            return []

        print("\n--- Student Records (File) ---")
        print(json.dumps(students, indent=4))
        return students

    def add_student(self) -> None:
        """Prompt user for student details and persist the new record."""
        print("\n--- Add New Student ---")
        student_name = input("Enter student name: ").strip()
        if not student_name:
            print("Student name cannot be empty.")
            return

        try:
            student_age = int(input("Enter student age: ").strip())
            if student_age <= 0:
                print("Age must be a positive integer.")
                return
        except ValueError:
            print("Invalid input for age. Must be a valid integer.")
            return

        student_grade = input("Enter student grade (e.g. 10th, 11th, A): ").strip()

        students = self.load_students()

        # Generate a unique 3-digit ID
        existing_ids = {student.get("id") for student in students if "id" in student}
        new_id = random.randint(100, 999)
        while new_id in existing_ids:
            new_id = random.randint(100, 999)

        new_student = {
            "id": new_id,
            "name": student_name,
            "age": student_age,
            "grade": student_grade,
        }

        students.append(new_student)
        if self.save_students(students):
            print(f"\nStudent '{student_name}' (ID: {new_id}) added successfully!")

    def search_student(self) -> list:
        """Search and display students by name (case-insensitive substring match).

        Returns:
            list: List of matching student records.
        """
        print("\n--- Search Student ---")
        search_query = input("Enter student name to search: ").strip()
        if not search_query:
            print("Search query cannot be empty.")
            return []

        students = self.load_students()
        found_students = [
            student
            for student in students
            if search_query.lower() in student.get("name", "").lower()
        ]

        if found_students:
            print(f"\n--- Search Results for '{search_query}' ({len(found_students)} found) ---")
            print(json.dumps(found_students, indent=4))
        else:
            print(f"No student found with name matching: '{search_query}'")

        return found_students

    def update_student(self) -> None:
        """Update an existing student's details (age or grade) by ID or name."""
        print("\n--- Update Student ---")
        identifier = input("Enter student ID or exact name to update: ").strip()
        if not identifier:
            print("Input cannot be empty.")
            return

        students = self.load_students()
        target_student = None

        for student in students:
            if str(student.get("id")) == identifier or student.get("name", "").lower() == identifier.lower():
                target_student = student
                break

        if not target_student:
            print(f"No student found matching '{identifier}'.")
            return

        print(f"\nTarget Student Found:\n{json.dumps(target_student, indent=4)}")
        print("Leave blank if you do not want to change a value.")

        new_name = input(f"Enter new name [{target_student.get('name')}]: ").strip()
        if new_name:
            target_student["name"] = new_name

        new_age = input(f"Enter new age [{target_student.get('age')}]: ").strip()
        if new_age:
            try:
                age_val = int(new_age)
                if age_val > 0:
                    target_student["age"] = age_val
                else:
                    print("Age must be positive. Keeping previous age.")
            except ValueError:
                print("Invalid integer for age. Keeping previous age.")

        new_grade = input(f"Enter new grade [{target_student.get('grade')}]: ").strip()
        if new_grade:
            target_student["grade"] = new_grade

        if self.save_students(students):
            print(f"\nStudent record updated successfully!")
            print(json.dumps(target_student, indent=4))

    def remove_student(self) -> None:
        """Remove student record(s) by ID or name and update the file."""
        print("\n--- Remove Student ---")
        identifier = input("Enter student ID or name to remove: ").strip()
        if not identifier:
            print("Input cannot be empty.")
            return

        students = self.load_students()
        remaining_students = [
            student
            for student in students
            if str(student.get("id")) != identifier and student.get("name", "").lower() != identifier.lower()
        ]

        removed_count = len(students) - len(remaining_students)

        if removed_count > 0:
            if self.save_students(remaining_students):
                print(f"Successfully removed {removed_count} student record(s) matching '{identifier}'.")
        else:
            print(f"No student found matching '{identifier}'.")


# Alias for backward compatibility if imported elsewhere
Students = StudentManager


def main():
    """Main program loop and CLI menu navigation."""
    print("Welcome to the Student Management System (File Handling)")
    manager = StudentManager("student.json")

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
                manager.view_students()
            case "2":
                manager.add_student()
            case "3":
                manager.search_student()
            case "4":
                manager.update_student()
            case "5":
                manager.remove_student()
            case "6":
                print("Exiting Student Management System. Goodbye!")
                break
            case _:
                print("Invalid choice. Please select an option from 1 to 6.")


if __name__ == "__main__":
    main()
