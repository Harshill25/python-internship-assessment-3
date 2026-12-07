class Person:
    def show_name(self, name):
        print("Name:", name)


class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")


class Student(Person):
    def study(self):
        print("Student is studying")


teacher = Teacher()
student = Student()

teacher.show_name("Mr. Patel")
teacher.teach()

student.show_name("Harshil")
student.study()