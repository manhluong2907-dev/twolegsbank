class Student:
    def __init__ (self, name, age, id):
        self.name = name
        self.age = age
        self.id = id
    
    def show_info(self):
        print("Name: ", self.name)
        print("Age: ", self.age)
        print("ID: ", self.id)

class StudentManager:
    def __init__(self):
        self.lst = []
    
    def add_student(self, student):
        self.lst.append(student)
    
    def show_all(self):
        for i in self.lst:
            i.show_info()

manager = StudentManager()

s1 = Student("Nam",20,"SV01")
s2 = Student("An",21,"SV02")

manager.add_student(s1)
manager.add_student(s2)

manager.show_all()