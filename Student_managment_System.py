class Student:
    def __init__(self, name, marks)
        self.name = name
        self.marks = marks

    def get_average(self):
        total = 0
        for m in self.marks:
            total += m
        return total / len(self.mark)

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Average:", self.get_average())


def add_student(student_list, student):
    student_list.append(student)


def find_topper(student_list):
    topper = None
    highest = 0

    for s in student_list:
        avg = s.get_average()
        if avg > highest:
            highest = avg
            topper = s
    
    return topper


students = []

s1 = Student("Ali", [80, 70, 90])
s2 = Student("Sara", [85, 95, 88])
s3 = Student("John", [])

add_student(students, s1)
add_student(students, s2)
add_student(students, s3)

topper = find_topper(students)

print("Topper is:", topper.name)

for s in students
    s.display()
