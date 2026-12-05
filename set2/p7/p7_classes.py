# name: your full name
# section: your section
# course: ELEC 4 - Python Programming
# activity: P7 - Student Management System with Classes
# date: december 5, 2026

# represents a subject in the school system
class Subject:
    # initializes the subject information
    def __init__(self, subject_code, subject_name, units):
        self.subject_code = subject_code
        self.subject_name = subject_name
        self.units = units

    # displays the subject information
    def display_subject(self):
        print(f"Subject Code: {self.subject_code}")
        print(f"Subject Name: {self.subject_name}")
        print(f"Units: {self.units}")


# represents a student and their academic information
class Student:
    # initializes the student information and private grade attribute
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0
        self.set_grade(grade)

    # returns the student's private grade
    def get_grade(self):
        return self.__grade

    # updates the private grade after validating its value
    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or isinstance(grade, bool):
            print("Invalid grade. Grade must be a number.")
            return False

        if not 0 <= grade <= 100:
            print("Invalid grade. Grade must be between 0 and 100.")
            return False

        self.__grade = grade
        return True

    # displays the student's information
    def display_student(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")
        print(f"General Average: {self.get_grade():.2f}")

    # updates the student's name and course information
    def update_student(self, name, course):
        if name.strip():
            self.name = name.strip()

        if course.strip():
            self.course = course.strip()


# represents a section that manages multiple student objects
class Section:
    # initializes the section information and student list
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    # adds a student object to the section
    def add_student(self, student):
        self.students.append(student)
        print(f"{student.name} added to {self.section_name}.")

    # displays all students belonging to the section
    def display_students(self):
        print(f"\n========== {self.section_name} STUDENTS ==========")

        if not self.students:
            print("No students in this section.")
            return

        for student in self.students:
            print()
            student.display_student()
            print("-------------------------------------")


# creates student objects and demonstrates how the classes work together
def main():
    section = Section("BSIT 4B")
    subject = Subject("ELEC4", "PYTHON PROGRAMMING", 3)

    print("\n========== SUBJECT INFORMATION ==========")
    subject.display_subject()

    student1 = Student("2026-001", "Lee Harvey Munar", "BSIT", 92)
    student2 = Student("2026-002", "Arwind Santos", "BSIT", 88)
    student3 = Student("2026-003", "Pedro Penduko", "BSIT", 85)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("\n========== UPDATING STUDENT ==========")

    student2.update_student("Arwind Santos", "BSIT")
    student2.set_grade(86)

    print("Student record updated successfully!")

    section.display_students()


if __name__ == "__main__":
    main()


# this activity demonstrates object-oriented programming through related
# classes that represent students, subjects, and sections. each student
# stores personal information and uses methods to display and update records.
# private attributes and validation help protect student grade information.
# the section class manages multiple student objects in one collection.