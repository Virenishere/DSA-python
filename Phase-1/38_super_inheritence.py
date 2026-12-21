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
        super().__init__()
        print("Constructor of Manager")
    c = 3

# o = Employee4()
# print(o.a)

# o = Programmer3()
# print(o.a, o.b)

o = Manager2()
print(o.a,o.b,o.c)
