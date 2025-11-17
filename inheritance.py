class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Hello, my name is {self.name}.")
    
class Student(Person): # inherits from Person class
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

    def marks(self):
        print(f"{self.name} I am a student with grade: {self.grade}")
    
class Teacher(Person): # inherits from Person class
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def teach(self):
        print(f"{self.name} teaches {self.subject}.")
    

t1= Teacher("Mr. Smith", "Mathematics")
s1= Student("Alice", "A")
t1.teach()
s1.marks()