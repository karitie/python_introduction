def myfunction():
    print("This is my function")

myfunction()
myfunction()
myfunction()

# function with parameter
def students(name,age,gender):
    print(f"Students name is {name}.")
    print(f"Students age is {age}.")
    print(f"Students gender is {gender}.")

students("Sam",21,"Male")
students("Teresia",20,"Female")

# function with a return value
def add_num(a,b):
    return a+b
result=add_num(2,3)
print(result)