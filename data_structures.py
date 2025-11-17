# list data structures
fruits=["banana","mangoes","oranges","apples"]
fruits.sort()
print(fruits)
print(f"I like eating {fruits[1]}")

# List is ordered
# list has indexes
# It's changeable
fruits[1]="pineapples"
print(f"I like eating {fruits[1]}")

#tuple datastructure
cars=("Mercedes","BMW","Nissan","Subaru")
print(cars)
print(f"{cars[0]} are manufactured in Germany")
# tuples are ordered
# has indexes
# value is unchangeable
# allows duplicate values

# Set data structure
names={"Sam","Mike","Terry","Tony"}
names.add("Victoria")
print(names)

#set are unordered
#does not allow duplicate

#dictionary data structure
staff={"Name":"Sam","Age":21,"Gender":"Male"}
print(f"Staff name is {staff['Name']} and is {staff['Age']} years old.")

# have key value pairs