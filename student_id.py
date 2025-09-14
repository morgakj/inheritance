"""
Task 1

Create a class Person with attributes:

name

age

Then create a class Student that inherits from Person and adds:

student_id

course

👉 Finally, write a method in Student to display the student’s full info.

✅ Step-
"""
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
class Student(Person):
    def __init__(self, name, age,student_id,course):
        super().__init__( name,age)
        self.student_id =student_id
        self.course =course
    def full_name(self):
        return f"{self.name} {self.age} {self.student_id}  {self.course} "
student1 =Student("justice",23, "x213","python")
student2 =Student("morgak",24 ,"x214","javascript")
print(student1.__dict__)
print(student1.full_name())