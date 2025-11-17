# define a class
class student:
    #define a constructor
    def __init__(self,name,score):
        self.name=name
        self.score=score
    #define a method
    def display(self):
        print(f"Name:{self.name} Score:{self.score}")
    #define a method to check if student passes
    def check_pass(self):
        return self.score>=50
    
#create objects
s1=student("Sam",85)
s2=student("Teresia",90)

#use methods
s1.display()
print(f"passed status: {s1.check_pass()}")