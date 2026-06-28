class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print(f"Name   : {self.name}")
        print(f"Age    : {self.age}")
        print(f"Course : {self.course}")
        print("-" * 30)


students = []

while True:
    print("\nEnter Student Details")

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    student = Student(name, age, course)
    students.append(student)

    choice = input("\nDo you want to enter another student? (yes/no): ").lower()

    if choice == "no" or choice == "n":
        break

print("\n===== Student Details =====")

for i, student in enumerate(students, start=1):
    print(f"\nStudent {i}")
    student.display()