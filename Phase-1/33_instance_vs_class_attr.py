class Employee:
    language = "Py" # This is a class attribute
    salary = 120000

harry = Employee()
harry.name = "Harry" # This is an instance attribute 
harry.language = "Javascript" # This is an instance attribute 
print(harry.name ,harry.language, harry.salary) 

# instance attributes, takes preferences over class attributes during assignment and retrieval.
