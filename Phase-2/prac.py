# ransomNote – the word you want to create.
# magazine – the letters available to create that word.

# magazine = "aab"
# count = {}

# for char in magazine:
#     if char in count:
#         count[char] += 1
#     else:
#         count[char] = 1
# print(count)

# ransomNote = "aa"
# for char in ransomNote:
#     if char in count:
#         print("Yes found")
#     else:
#         print("No not here")


# class Solution:
#     def canConstruct(self, ransomNote: str, magazine: str) -> bool:
#         count = {}

#         for char in magazine:
#             if char in count: 
#                 count[char] += 1
#             else:
#                 count[char] = 1

#         for char in ransomNote:
#             if char in count:
#                 count[char] -= 1

#                 if count[char] < 0:
#                     return False 
#             else:
#                 return False
#         return True

# arr = [1,3,4,5]
# k = 2
# found = False
# for i in range(len(arr)):
#   # print("1", arr[i])
#   for j in range(i, len(arr)):
#     if k == arr[i] + arr[j]:
#       print(arr[i], arr[j])
#       found = True
# if not found:
#     print("no logic")


# class Solution:
#     def minPathSum(self, grid: list[list[int]]) -> int:
#         for i in range(len(grid)):
#             print(grid[i])

# grid = [[1,3,1],[1,5,1],[4,2,1]]

# new_print = Solution()
# new_print.minPathSum(grid)


# nums = [1,1,0,1,1,1,0]
# arr_for_ones = []
# temp = []
# for i in nums:
#     if i == 1:
#         temp.append(i)
#     else:
#         if temp:
#             arr_for_ones.append(temp)
#             temp = []
# if temp:
#     arr_for_ones.append(temp)

# data = len(max(arr_for_ones))

# print(arr_for_ones)
# print(data)

# class Solution:
#     def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
#         arr_of_ones = []
#         temp = []

#         for i in nums:
#             if i == 1:
#                 temp.append(i)
#             else:
#                 if temp:
#                     arr_of_ones.append(temp)
#                     temp = []
#         if temp:
#             arr_of_ones.append(temp)

#         if len(arr_of_ones) == 0:
#             return 0
#         data = len(max(arr_of_ones))

#         return data

# new_print = Solution()
# print(new_print.findMaxConsecutiveOnes(nums))

# arr = [1,1,0,0,1,1,1]
# arr_of_ones = []
# temp = []
# for i in range(len(arr)):
#     if arr[i] == 1:
#         temp.append(arr[i])
#     else:
#         if temp:
#             arr_of_ones.append(temp)
#             temp = []
# print(arr_of_ones)



# class Solution:
#     def removeElement(self, nums: list[int], val: int) -> int:
#         k = 0
#         for i in nums:
#             if i != val:
#                 nums[k] = i
#                 k+=1
#         return k
# new_print = Solution()
# nums = [3, 3, 1, 2, 3, 4]
# val = 3
# print(new_print.removeElement(nums,val))


# arr = [17, 18, 5, 4, 6, 1]
# max_right = -1
# for i in range(len(arr)-1,-1,-1):
#     current = arr[i]
#     arr[i] = max_right

#     if current > max_right:
#         max_right = current
# print(arr)        

# Input: s = "abab"
# Input: s = "aba"
# Input: s = "abcabcabcabc"

# s = "abcabcabcabc"
# meaning equal no of char
# d = {}
# count = 0
# for i in s:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1

# if len(set(d.values())) == 1:
#     print(True)
# else:
#     print(False)

# class Solution:
#     def repeatedSubstringPattern(self, s: str) -> bool:
#         n = len(s)

#         for i in range(1,n):
#             substring = s[:i]

#             if substring * (n // i) == s:
#                 return True
#         return False


# text = "r"

# if len(text) == 1 : 
#     print("enter word not char")
# elif text == text[::-1]:
#     print("pallindrome")
# else:
#     print("not a pallindrome")

# stack = []
# stack.append(10)
# stack.append(20)
# stack.append(30)
# print(stack)

# stack.pop()
# print(stack)

# print(stack[-1])

def reverse_string(s):
    stack = []
    
    for char in s:
        stack.append(char)
    
    res = ""
    while stack:
        res += stack.pop()
        
    return res

# print(reverse_string("hello"))


# def is_valid(s):
#     stack = []
#     pairs = {
#         ')':'(',
#         '}':'{',
#         ']':'[',
#     }
    
#     for char in s:
#         if char in '({[':
#             stack.append(char)
#         else:
#             if not stack or stack[-1] != pairs[char]:
#                 return False
            
#             stack.pop()
        
        
#     return len(stack) == 0


# print(is_valid("({[]})"))
# print(is_valid("({[})"))


# class Stack:
#     def __init__(self):
#         self.stack = []
    
#     def push(self,val):
#         self.stack.append(val)
    
#     def pop(self):
#         if not self.stack:
#             return "Stack is empty"   
#         return self.stack.pop()
    
#     def peek(self):
#         if not self.stack:
#             return "Stack is empy"
        
#         return self.stack[-1]
    
#     def is_empty(self):
#         return len(self.stack) == 0

# s = Stack()

# s.push(10)
# s.push(20)
# s.push(30)

# print(s.pop())
# print(s.peek())


#singly linked list

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)

n1.next = n2
n2.next = n3

def print_list(head):
    current = head
    
    while current:
        print(current.data)
        current = current.next
        
# print_list(n1)

def insert_beginning(head,val):
    new_node = Node(val)
    
    new_node.next = head
    
    return new_node

head = n1
head = insert_beginning(head,5)
print_list(head)