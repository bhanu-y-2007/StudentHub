
import sqlite3
from pathlib import Path

DATABASE = Path(__file__).with_name("students.db")


def create_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            course TEXT NOT NULL
        )
    """)

    # Add marks column to existing databases if needed
    columns = connection.execute(
        "PRAGMA table_info(students)"
    ).fetchall()

    column_names = [column[1] for column in columns]

    if "marks" not in column_names:
        connection.execute(
            "ALTER TABLE students ADD COLUMN marks REAL DEFAULT 0"
        )

    connection.commit()
    connection.close()


def add_student(name, age, course):
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.execute(
            """
            INSERT INTO students (name, age, course)
            VALUES (?, ?, ?)
            """,
            (name, age, course)
        )
        return cursor.lastrowid


def get_all_students():
    with sqlite3.connect(DATABASE) as connection:
        return connection.execute(
            "SELECT * FROM students ORDER BY id"
        ).fetchall()


def search_student(student_id):
    with sqlite3.connect(DATABASE) as connection:
        return connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()


def update_student(student_id, name, age, course):
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.execute(
            """
            UPDATE students
            SET name = ?, age = ?, course = ?
            WHERE id = ?
            """,
            (name, age, course, student_id)
        )
        return cursor.rowcount > 0


def delete_student(student_id):
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )
        return cursor.rowcount > 0


def add_marks(student_id, marks):
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.execute(
            "UPDATE students SET marks = ? WHERE id = ?",
            (marks, student_id)
        )
        return cursor.rowcount > 0


def get_student_report(student_id):
    with sqlite3.connect(DATABASE) as connection:
        return connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()
def export_students():
    import csv

    students = get_all_students()

    with open("students_export.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Name",
            "Age",
            "Course",
            "Marks"
        ])

        writer.writerows(students)

    return len(students)