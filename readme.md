# Student Management System

A command-line interface (CLI) application built in Python to manage student records. It allows users to view, add, search, and remove student data with an interactive menu.

---

## 📋 Features

- **View All Students**: Displays all stored student records formatted in clean JSON.
- **Add Student**: Creates a new student record with auto-generated 3-digit IDs and validated age and marks inputs.
- **Search Student**: Finds students using case-insensitive partial or full name matching.
- **Remove Student**: Deletes a student record by name with feedback on whether the record was found.
- **Menu-Driven Interface**: Uses Python's `match/case` statement for clear, robust navigation including an exit option.

---

## 🗂️ Data Structure

Each student record is stored as a dictionary with the following schema:

```json
{
    "id": 101,
    "name": "Student Name",
    "age": 14,
    "marks": 88.5
}
```

---

## ⚙️ Menu Options & Functionality

| Option | Action | Description |
| :---: | :--- | :--- |
| **1** | **View All Students** | Prints all student records in readable JSON format. |
| **2** | **Add Student** | Prompts for `name`, `age` (integer), and `marks` (numeric), assigns a random ID (`100`–`999`), and appends to the list. |
| **3** | **Search Student** | Searches students by name (case-insensitive substring match). |
| **4** | **Remove Student** | Removes matching student(s) by name. |
| **5** | **Exit** | Exits the application cleanly. |

---

## 🚀 How to Run

1. Open your terminal and navigate to the project directory:
   ```bash
   cd project-student-management-system
   ```

2. Run the application:
   ```bash
   python3 main.py
   ```
