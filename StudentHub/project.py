
from database import (
    create_database,
    add_student,
    get_all_students,
    search_student,
    update_student,
    delete_student,
    add_marks,
    get_student_report,
    export_students
)

from helpers import (
    validate_name,
    validate_age,
    validate_marks
)


def register_student():
    print("\n--- STUDENT REGISTRATION ---")

    name = input("Enter student name: ").strip()

    if not validate_name(name):
        print("Name cannot be empty.")
        return

    try:
        age = int(input("Enter student age: "))
        if not validate_age(age):
            print("Invalid age. Age must be between 1 and 120.")
            return
    except ValueError:
        print("Age must be a number.")
        return

    course = input("Enter student course: ").strip()

    if not validate_name(course):
        print("Course cannot be empty.")
        return

    student_id = add_student(name, age, course)

    print("Student registered successfully!")
    print("Student ID:", student_id)


def view_students():
    students = get_all_students()

    print("\n--- REGISTERED STUDENTS ---")

    if not students:
        print("No students registered yet.")
        return

    for student in students:
        print(
            f"ID: {student[0]} | "
            f"Name: {student[1]} | "
            f"Age: {student[2]} | "
            f"Course: {student[3]} | "
            f"Marks: {student[4]}"
        )


def search_student_menu():
    print("\n--- SEARCH STUDENT ---")

    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    student = search_student(student_id)

    if student:
        print("\nStudent Found!")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Course:", student[3])
        print("Marks:", student[4])
    else:
        print("Student not found.")


def update_student_menu():
    print("\n--- UPDATE STUDENT ---")

    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    student = search_student(student_id)

    if not student:
        print("Student not found.")
        return

    name = input("Enter new name: ").strip()

    if not validate_name(name):
        print("Name cannot be empty.")
        return

    try:
        age = int(input("Enter new age: "))
        if not validate_age(age):
            print("Invalid age. Age must be between 1 and 120.")
            return
    except ValueError:
        print("Age must be a number.")
        return

    course = input("Enter new course: ").strip()

    if not validate_name(course):
        print("Course cannot be empty.")
        return

    if update_student(student_id, name, age, course):
        print("Student updated successfully!")
    else:
        print("Update failed.")


def delete_student_menu():
    print("\n--- DELETE STUDENT ---")

    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    student = search_student(student_id)

    if not student:
        print("Student not found.")
        return

    confirm = input("Confirm deletion? (yes/no): ").strip().lower()

    if confirm == "yes":
        if delete_student(student_id):
            print("Student deleted successfully!")
        else:
            print("Deletion failed.")
    else:
        print("Deletion cancelled.")


def add_marks_menu():
    print("\n--- ADD STUDENT MARKS ---")

    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    student = search_student(student_id)

    if not student:
        print("Student not found.")
        return

    try:
        marks = float(input("Enter marks (0-100): "))

        if not validate_marks(marks):
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Enter marks as a number.")
        return

    if add_marks(student_id, marks):
        print("Marks saved successfully!")
    else:
        print("Could not save marks.")


def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


def get_result_status(marks):
    if marks >= 50:
        return "Pass"
    return "Fail"


def get_performance_remark(marks):
    if marks >= 90:
        return "Excellent"
    elif marks >= 75:
        return "Very Good"
    elif marks >= 50:
        return "Good"
    else:
        return "Needs Improvement"


def student_report_menu():
    print("\n--- STUDENT ACADEMIC REPORT ---")

    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    student = get_student_report(student_id)

    if not student:
        print("Student not found.")
        return

    marks = student[4]
    grade = calculate_grade(marks)
    status = get_result_status(marks)
    remark = get_performance_remark(marks)

    print("\n========== STUDENT REPORT ==========")
    print("Student ID:", student[0])
    print("Name:", student[1])
    print("Age:", student[2])
    print("Course:", student[3])
    print("Marks:", marks, "/ 100")
    print("Grade:", grade)
    print("Result:", status)
    print("Remark:", remark)
    print("====================================")


def export_students_menu():
    print("\n--- EXPORT STUDENT DATA ---")

    count = export_students()

    print("Student data exported successfully!")
    print("Total students exported:", count)
    print("File created: students_export.csv")


def main():
    create_database()

    while True:
        print("\n================================")
        print("          STUDENTHUB")
        print("   STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Register Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Marks")
        print("7. View Academic Report")
        print("8. Exit")
        print("9. Export Students to CSV")
        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student_menu()
        elif choice == "4":
            update_student_menu()
        elif choice == "5":
            delete_student_menu()
        elif choice == "6":
            add_marks_menu()
        elif choice == "7":
            student_report_menu()
        elif choice == "8":
            print("Thank you for using StudentHub!")
            break
        elif choice == "9":
            export_students_menu()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
