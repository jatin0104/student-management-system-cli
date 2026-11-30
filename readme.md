# Student Management System

A Python command-line interface (CLI) application for managing student records. This repository includes two implementations catering to different storage architectures:

1. **In-Memory Management (`main.py`)**: Fast, lightweight, session-based storage using in-memory Python data structures.
2. **Persistent File-Based Management (`file_handling_system.py`)**: Object-oriented storage that persists all records to a JSON file (`student.json`).

---

## 📋 Features

- **View All Students**: Displays all stored student records formatted in clean JSON.
- **Add Student**: Creates a new student record with input validation and guaranteed unique 3-digit IDs.
- **Search Student**: Finds students by ID or through case-insensitive name matching.
- **Update Student**: Modifies student details (such as age, grade, or marks) while retaining existing values if left blank.
- **Remove Student**: Safely deletes a student record by ID or name with clear status feedback.
- **Menu-Driven CLI**: Uses Python's `match/case` statement for clear, robust navigation.

---

## 🗂️ Project Structure

```text
project-student-management-system/
├── file_handling_system.py   # Class-based, persistent JSON file storage
├── main.py                   # Function-based, in-memory list storage
├── student.json              # Persistent JSON database for file_handling_system.py
└── readme.md                 # Project documentation
```

---

## 💾 Implementation Comparison

| Feature | `main.py` (In-Memory) | `file_handling_system.py` (File Handling) |
| :--- | :--- | :--- |
| **Storage Architecture** | Python in-memory `list` | Persistent JSON file (`student.json`) |
| **Design Pattern** | Procedural / Functional | Object-Oriented (`StudentManager` class) |
| **Data Persistence** | Lost when program exits | Persists across program restarts |
| **Record Schema** | `id`, `name`, `age`, `marks` | `id`, `name`, `age`, `grade` (+ nested fields supported) |
| **Error Handling** | Type validation for age and marks | JSON decoding safeguards, OS file handling, input validation |

---

## 📊 Data Schemas

### In-Memory Record Schema (`main.py`)

```json
{
    "id": 101,
    "name": "Randy",
    "age": 12,
    "marks": 85.0
}
```

### Persistent JSON Record Schema (`student.json` / `file_handling_system.py`)

```json
{
    "id": 101,
    "name": "Aarav Sharma",
    "age": 16,
    "grade": "11th"
}
```

*(Note: `file_handling_system.py` preserves additional metadata if pre-existing in `student.json`, such as courses, scores, and guardian details).*

---

## ⚙️ Menu Options

Both programs provide a unified, intuitive menu:

| Option | Action | Description |
| :---: | :--- | :--- |
| **1** | **View All Students** | Prints all student records in readable JSON format. |
| **2** | **Add Student** | Prompts for student details, validates input, assigns unique ID, and saves. |
| **3** | **Search Student** | Searches students by ID or case-insensitive name substring. |
| **4** | **Update Student** | Allows updating student fields by specifying their ID or exact name. |
| **5** | **Remove Student** | Deletes student record(s) matching by ID or name. |
| **6** | **Exit** | Exits the CLI application cleanly. |

---

## 🚀 How to Run

### Prerequisites
- Python 3.10+ (for `match/case` syntax support)

### Running In-Memory Mode
```bash
python3 main.py
```

### Running Persistent File-Handling Mode
```bash
python3 file_handling_system.py
```
