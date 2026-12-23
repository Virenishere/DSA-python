# dictionary merge and update operators
# New operators | and | - allow for merging and updating dictionaries

dict1 = {'a' : 1,'b' : 2}
dict2 = {'b' : 3, 'c' : 4}
merged = dict1 | dict2
# print(merged)  # output: {'a': 1, 'b': 3, 'c': 4}

# with (
#     open('file1.txt') as f1,
#     open('file2.txt') as f2,
# ):
#     pass #Process files


# error handling 

# try :
#     a = int(input("Hey, Enter a number:"))
#     print(a)
# except ValueError as v: # except error handling by defining 
#     print(v)
# except Exception as e:
#     print(e)
    
# raise except error 
# a = int(input("Enter a number: "))
# b = int(input("Enter a second number: "))

# if b == 0:
#     raise ZeroDivisionError("Hey our program is not meant to divide numbers by zero")
# else:
#     print(f"The division a/b is {a/b}")
    
# try with else
# try:
#     a = int(input("Hey, Enter a number: "))
#     print(a)

# except Exception as e:
#     print(e)

# else:
#     print("I m inside else")

# try with finally 
# finally even run though we ran return inside of function to complete its try-except-finally cycle
def main():
    try:
        a = int(input("Hey, Enter a number: "))
        print(a)
        return 
    except Exception as e:
        print(e)
        return 
    finally:
        print("Hey I am inside of finally")

# main()

