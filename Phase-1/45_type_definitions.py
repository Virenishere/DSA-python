#advance types
from typing import List,Tuple,Dict,Union

# type definition for integers 
n : int = 5

# type definition in strings 
name : str = "Viren"

# type definition in functions 
def sum(a : int,b : int) -> int:
    return a+b


###### ADVANCES TYPING
#list of integers
numbers: List[int] = [1,2,3,4,5,6]

#tupe of a string and integer
person: Tuple[str,int]  = ("Alice" , 30)

#dictionary with string keys and integers values
scores: Dict[str,int] = {"Alice" : 90 , "Bob" : 85}

#union type for variables that can hold multiple types
identifier: Union[int, str] = "ID123"
identifier = 12345 # also valid