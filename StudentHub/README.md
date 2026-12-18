StudentHub – Student Management System

Video Demo

https://www.dropbox.com/scl/fi/6jqu7fo99fdx4yw5qj11g/Video-Project-Made-with-Clipchamp_1797437040085.mp4?rlkey=88ptxtamxfqkuslxmexjy6zuu&dl=0

Description

StudentHub is a Python-based Student Management System developed as my CS50P final project.

The application helps users manage student information using a simple menu-driven interface. It uses SQLite to store student records permanently.

Features

- Register new students.
- View all registered students.
- Search for students using their ID.
- Update student information.
- Delete student records.
- Add student marks.
- Generate academic reports with automatic grades.
- Export student records to a CSV file.

Technologies Used

- Python
- SQLite3
- CSV module
- Pytest

Project Files

- "project.py" – Main application and menu system.
- "database.py" – Database operations.
- "helpers.py" – Helper functions.
- "test_project.py" – Automated tests.
- "students.db" – SQLite database, created automatically.
- "students_export.csv" – Exported student records.

How to Run

1. Install Python.

2. Open the project folder in VS Code.

3. Open the terminal.

4. Run:
   
   "python project.py"

How to Run Tests

Run:

"python -m pytest test_project.py"

Design

I used SQLite because it allows student records to be stored permanently. I separated database operations from the main application to make the code easier to organize and maintain.

The grading system calculates grades automatically based on student marks. The CSV export feature allows student records to be opened in spreadsheet applications.

This project helped me practise Python functions, loops, conditionals, exception handling, SQL, file handling, and automated testing.