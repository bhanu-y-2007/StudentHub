# StudentHub – Student Management System

#### Video Demo

[Watch StudentHub Video Demo]
https://www.dropbox.com/scl/fi/6jqu7fo99fdx4yw5qj11g/Video-Project-Made-with-Clipchamp_1797437040085.mp4?rlkey=88ptxtamxfqkuslxmexjy6zuu&dl=0
## Description

StudentHub is a Python-based Student Management System developed as my final project for Harvard University's CS50's Introduction to Programming with Python (CS50P).

The main purpose of this application is to provide a simple and organized way to manage student information and academic records. It uses a menu-driven command-line interface that allows users to perform different student management operations easily.

The application uses SQLite to store student information permanently in a database. This means that student records remain available even after the program is closed and restarted.

StudentHub also includes an academic grading system that automatically calculates grades based on student marks. Additionally, users can export student records into a CSV file, which can be opened using spreadsheet applications such as Microsoft Excel.

## Features

StudentHub provides the following features:

- **Register New Students:** Add new students by entering their required information.
- **View All Students:** Display all registered student records.
- **Search Students:** Find individual students using their unique student ID.
- **Update Student Information:** Modify existing student details.
- **Delete Student Records:** Remove student information from the database.
- **Add Student Marks:** Record academic marks for students.
- **Generate Academic Reports:** Generate student academic reports with automatically calculated grades.
- **Export to CSV:** Export student records into a CSV file for external use.

## Technologies Used

The project was developed using the following technologies:

- **Python:** Main programming language used to develop the application.
- **SQLite3:** Database system used to store student information permanently.
- **CSV Module:** Used to export student records into CSV format.
- **Pytest:** Used for automated testing of application functions.

## Project Files

The project contains the following files:

- `project.py` – Main application file containing the main function, menu system, and core application functionality.
- `database.py` – Handles database-related operations, including storing, retrieving, updating, and deleting student records.
- `helpers.py` – Contains reusable helper functions used throughout the application.
- `test_project.py` – Contains automated test functions written using pytest to verify the functionality of the application.
- `students.db` – SQLite database file used to store student information.
- `students_export.csv` – CSV file used to store exported student records.

## Installation and Setup

To run StudentHub on your computer, follow these steps:

1. Install Python on your computer.
2. Download or clone the project repository from GitHub.
3. Open the project folder using Visual Studio Code or another Python editor.
4. Open the terminal inside the project directory.
5. Install the required testing library:

```bash
pip install pytest
```

## How to Run

After completing the installation, execute the following command in the terminal:

```bash
python project.py
```

The application will start and display a menu containing the available student management operations.

Choose an option from the menu and follow the instructions displayed by the application.

## How to Run Tests

StudentHub includes automated tests to check important application functions.

To execute the tests, run:

```bash
python -m pytest test_project.py
```

Pytest will automatically discover and execute the test functions in `test_project.py` and display the results.

## Database Management

StudentHub uses SQLite3 for database management.

SQLite was selected because it is lightweight, does not require a separate database server, and integrates easily with Python.

Student information is stored in a database, allowing records to remain available between application sessions.

The database module separates database operations from the main application logic, making the project easier to maintain and organize.

## Automatic Grading System

One of the important features of StudentHub is its automatic grading system.

Users can enter student marks, and the application calculates the corresponding grades automatically.

This feature helps organize academic performance information and makes it easier to generate student academic reports.

## CSV Export

StudentHub also provides a CSV export feature.

Student records can be exported into a CSV file, allowing users to access the information outside the application.

CSV files are compatible with spreadsheet applications such as Microsoft Excel and Google Sheets.

## Design Decisions

During development, I made several design decisions to keep the application organized and maintainable.

I chose SQLite because it provides permanent data storage without requiring a complex database server.

I separated the database operations into `database.py` instead of placing all the code in one file. This makes the application easier to understand, maintain, and extend.

I also created `helpers.py` to organize reusable functions and reduce unnecessary code duplication.

The menu-driven interface was selected because it provides a straightforward way for users to interact with the application through the terminal.

Finally, I included automated tests using pytest to verify important functions and improve the reliability of the application.

## What I Learned

Developing StudentHub helped me apply the Python programming concepts I learned throughout CS50P.

Through this project, I gained practical experience with:

- Python functions and modular programming.
- Loops and conditional statements.
- Exception handling and input validation.
- SQLite database operations and SQL queries.
- Reading and writing CSV files.
- Organizing Python programs across multiple files.
- Writing automated tests using pytest.
- Building a complete command-line application.

This project allowed me to combine several Python concepts into one practical application and improve my problem-solving and software development skills.

## Author

**Bhanu Yeddu**

GitHub: [@bhanu-y-2007](https://github.com/bhanu-y-2007)

Project: [StudentHub – Student Management System](https://github.com/bhanu-y-2007/StudentHub)

---

*Developed as the Final Project for Harvard's CS50P – Introduction to Programming with Python.*