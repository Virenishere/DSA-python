#single inheritance 
# single inheritance occurs when child class inherits only a single parent class.
#BASE #parent class
#|||
#VVV
#Derived #it is derived parent class it maded

class Employee:
    company = "ITC"
    def show(self):
        print(f"The name of the employee is {self.name} and the salary is {self.salary}")


class Programmer(Employee):
    company = "ITC Infotech"
    def showLanguage(self):
        print(f"The name is {self.company} and he is good with {self.salary}")

# a = Employee()
# a.name = "Rahul"
# a.salary = 50000

# b = Programmer()
# b.name = "Virender"
# b.salary = 80000

# b.showLanguage()
# print(a.company , b.company)

#multiple inheritance
#parent 1  parent2
#|||       #|||
#||||||||||||||      
      #|||
      #VVV
     #Child  
# multiple inheritance occurs when the child class inherits from more then one parent classes. 
class Employee1:
    company = "ITC"
    def show(self):
        print(f"The name of the employee is {self.name} and the salary is {self.salary}")

class Coder:
    language = "Python"
    def printLanguages(self):
        print(f"Out of all the languages here is your language: {self.language}")


class Programmer1(Employee, Coder):
    company = "ITC Infotech"
    def showLanguage(self):
        print(f"The name is {self.company} and he is good with {self.salary}")
# a = Employee1()
# a.name = "Rahul"
# a.salary = 50000

# b = Programmer1()
# b.name = "Virender"
# b.salary = 80000

# b.show()
# b.printLanguages()
# b.showLanguage()

# multilevel inheritance
# when a child class becomes a parent for another child class. 
#Parent 
#|||
#VVV
#Child1
#|||
#VVV
#Child2 

class Employee3:
    a = 1
class Programmer2(Employee3):
    b = 2
class Manager(Programmer2):
    c = 3

# o = Employee3()
# print(o.a)

# o = Programmer2()
# print(o.a, o.b)

# o = Manager()
# print(o.a,o.b,o.c)

#super 
class Employee4:
    def __init__(self):
        print("Constructor of Employee")
    a = 1
class Programmer3(Employee4):
    def __init__(self):
            print("Constructor of Programmer")
    b = 2
class Manager2(Programmer3):
    def __init__(self):
            print("Constructor of Manager")
    c = 3

o = Employee4()
print(o.a)

o = Programmer3()
print(o.a, o.b)

o = Manager2()
print(o.a,o.b,o.c)
