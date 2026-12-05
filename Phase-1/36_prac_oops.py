class Programmer:
    company = "Microsoft"
    def __init__(self, name, salary, pincode):
        self.name = name
        self.salary = salary
        self.pincode = pincode 

# p = Programmer("Viren", 1200000, 110001)
# print(p.name, p.salary,p.pincode, p.company)
# h = Programmer("Harry", 1100000, 110002)
# print(h.name, h.salary, h.pincode, h.company)


class Calculator:
    def __init__(self, number):
        self.number = number
    
    def square_of_num(self):
        print(f"Square of num is: {self.number*self.number}")

    def cube_of_num(self):
        print(f"Cube of num is: {self.number*self.number*self.number}")

    def square_root_of_num(self):
        print(f"Square root of num is: {self.number**1/2}")

    @staticmethod
    def hello():
        print("hello world!")

# a = Calculator(4)
# a.hello()
# a.square_of_num()
# a.cube_of_num()
# a.square_root_of_num()    


class Demo:
    a = 4 # class attribute

# o = Demo()
# print(o.a) # Prints the class attribute because instance attribute is not present
# o.a = 0 # Instance arrtibute is set
# print(o.a)# Prints the instance attribute because instance attribute is present
# print(Demo.a) # Prints the class attribute

from random import randint

class Train:
    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is booket in train no: {self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"Train no: {self.trainNo} is running on time")

    def getFare(self, fro, to):
        print(f"Ticlet fare in train no: {self.trainNo} from {fro} to {to} is {randint(222,5555)}")

# t = Train(12345)
# t.book("Delhi", "Katgodam")
# t.getStatus()
# t.getFare("Delhi","Kathgodam")

class Tra:
    def __init__(slf, trainNo):
        slf.trainNo = trainNo

    def book(viren, fro, to):
        print(f"Ticket is booket in train no: {viren.trainNo} from {fro} to {to}")

    def getStatus(slf):
        print(f"Train no: {slf.trainNo} is running on time")

    def getFare(slf, fro, to):
        print(f"Ticlet fare in train no: {slf.trainNo} from {fro} to {to} is {randint(222,5555)}")

t = Tra(12345)
t.book("Delhi", "Katgodam")
t.getStatus()
t.getFare("Delhi","Kathgodam")
