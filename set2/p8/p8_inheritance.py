# name: lee harvey oswald munar
# section: iv-bsit-b
# course: elec 4 - python programming
# activity: p8 - inheritance and polymorphism
# date: december 5, 2026

# parent class that stores common person information
class Person:
    # initializes the person's name and age
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # displays basic person information
    def introduce(self):
        print(f"Hello! My name is {self.name} and I am {self.age} years old.")
    
# child class that represents a student
class Student(Person):
    # initializes the student using the parent class attributes
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # overrides the parent introduce method
    def introduce(self):
        print(
            f"Hi! I'm {self.name}, {self.age} years old. "
            f"I'm a student with ID {self.student_id}, "
            f"taking {self.course}."
        )

# child class that represents a teacher
class Teacher(Person):
    # initializes the teacher using the parent class attributes
    def __init__(self, name, age, subject, years_experience):
        super().__init__(name, age)
        self.subject = subject
        self.years_experience = years_experience

    # overrides the parent introduce method
    def introduce(self):
        print(
            f"Good day! I'm {self.name}, {self.age} years old. "
            f"I teach {self.subject} and have "
            f"{self.years_experience} years of experience."
        )

# creates different person objects and demonstrates polymorphism
def main():
    people = [
        Person("Mark Munar", 45),
        Student("Lee Harvey Munar", 21, "23-LN-5734", "BSIT"),
        Teacher("Mr. Dimaculangan", 38, "Life and Works of Rizal", 5)
    ]

    print("========== PERSON INTRODUCTIONS ==========")

    for person in people:
        person.introduce()


# runs the main function
if __name__ == "__main__":
    main()


# this program demonstrates inheritance because student and teacher inherit
# the common name and age attributes from the person parent class.
# both child classes use super().__init__() to initialize these shared attributes.
# each child class overrides the introduce() method to provide its own message.
# polymorphism is shown by storing different objects in one list and calling
# introduce() on each object using the same loop.