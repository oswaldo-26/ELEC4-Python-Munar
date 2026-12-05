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
            