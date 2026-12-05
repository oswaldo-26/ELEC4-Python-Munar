# name: your full name
# section: your section
# course: ELEC 4 - Python Programming
# activity: P7 - Student Management System with Classes
# date: december 5, 2026

import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "students.txt")


def load_records():
    students = []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = line.split("|")

                if len(parts) == 4:
                    student = {
                        "id": parts[0],
                        "name": parts[1],
                        "course": parts[2],
                        "average": parts[3]
                    }
                    students.append(student)

    except FileNotFoundError:
        print("No existing student file found.")

    return students


def save_records(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )


def display_students(students):
    if not students:
        print("\nNo student records found.")
        return

    print("\n========== STUDENT RECORDS ==========")

    for student in students:
        print(f"Student ID: {student['id']}")
        print(f"Full Name: {student['name']}")
        print(f"Course/Section: {student['course']}")
        print(f"General Average: {student['average']}")
        print("-------------------------------------")
    

# collects student information and adds a new record
# validates the input and saves the updated records
def add_student(students):
    print("\n========== ADD STUDENT ==========")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if any(student["id"] == student_id for student in students):
        print("Student ID already exists.")
        return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    if not name or not course:
        print("Name and Course/Section cannot be empty.")
        return

    try:
        average = float(input("Enter General Average: "))

        if not 0 <= average <= 100:
            print("Average must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid average. Please enter a number.")
        return

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": f"{average:.2f}"
    }

    students.append(student)
    save_records(students)
    print("Student added successfully!")

# searches for a student using their student ID
# displays the matching record if it exists
def search_student(students):
    print("\n========== SEARCH STUDENT ==========")

    student_id = input("Enter Student ID: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent found!")
            print(f"Student ID: {student['id']}")
            print(f"Full Name: {student['name']}")
            print(f"Course/Section: {student['course']}")
            print(f"General Average: {student['average']}")
            return

    print("Student record not found.")


# searches for a student and allows their information to be updated
# saves the changes after successful validation
def update_student(students):
    print("\n========== UPDATE STUDENT ==========")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent found!")
            print("Leave a field blank to keep its current value.")

            name = input(f"New Full Name [{student['name']}]: ").strip()
            course = input(f"New Course/Section [{student['course']}]: ").strip()
            average = input(f"New General Average [{student['average']}]: ").strip()

            new_average = student["average"]

            if average:
                try:
                    value = float(average)

                    if not 0 <= value <= 100:
                        print("Average must be between 0 and 100.")
                        return

                    new_average = f"{value:.2f}"

                except ValueError:
                    print("Invalid average. Update cancelled.")
                    return

            if name:
                student["name"] = name

            if course:
                student["course"] = course

            student["average"] = new_average

            save_records(students)
            print("Student updated successfully!")
            return

    print("Student record not found.")


# displays the main menu and handles the user's choices
def main():
    students = load_records()

    while True:
        print("\n====== STUDENT INFORMATION SYSTEM ======")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Record")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Exiting Student Information System...")
            break
        else:
            print("Invalid choice. Please select from 1 to 5.")


if __name__ == "__main__":
    main()

# this activity demonstrates file handling in python by creating a student
# information system that can add, display, search, and update student records.
# it uses text files to store and retrieve student information, allowing
# records to remain saved even after the program is closed.