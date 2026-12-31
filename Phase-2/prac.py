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

# head = n1
# head = insert_beginning(head,5)
# print_list(head)

def insert_end(head, val):
    new_node = Node(val)
    
    if head is None:
        return new_node
    
    current = head
    
    while current.next:
        current = current.next
    
    current.next = new_node
    return head

# head = n1
# head = insert_end(head,5)
# print_list(head)


def delete_node(head, val):
    if head is None:
        return None
    
    if head.data == val:
        return head.next
    
    current = head
    
    while current.next:
        
        if current.next.data == val:
            current.next = current.next.next
            break
        current = current.next
    
    return head
    
# head = n1
# head = delete_node(head, 20)
# print_list(head)

# Doubly Linked-List Node
class D_Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

n1 = D_Node(10)
n2 = D_Node(20)
n3 = D_Node(30)

n1.next = n2
n2.prev = n1

n2.next = n3
n3.prev = n2

# Traverse Forward
def trav_forw_list():
    current = n1
    while current:
        print(current.data)
        current = current.next

# trav_forw_list()

# Traverse Backward
def trav_backw_list():
    current = n3
    
    while current:
        print(current.data)
        current = current.prev

# trav_backw_list()


#queue 
queue = []
queue.append(10)
queue.append(20)
queue.append(30)

queue.pop(0) #takes O(n)
# print(queue)


from collections import deque

queue = deque()


# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)

# print(queue)

# # Dequeue
# queue.popleft()

# print(queue)

# # Front 
# print(queue[0])

# # Rear 
# print(queue[-1])


class Queue:
    def __init__(self):
        self.queue = deque()
        
    def enqueue(self, value):
        self.queue.append(value)
    
    def dequeue(self):
        if not self.queue:
            return "Queue is empty"
        
        return self.queue.popleft()
    
    def front(self):
        if not self.queue:
            return "Queue is empty"
        
        return self.queue[0]
    
    def is_empty(self):
        return len(self.queue) == 0

q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

# print(q.dequeue())
# print(q.front())


class Solution:
    def maximumSumOfHeights(self, heights: list[int]) -> int:
        n = len(heights)
        ans = 0
        
        for p in range(n):
            total = heights[p]
            
            curr = heights[p]
            for i in range(p-1,-1,-1):
                curr = min(curr, heights[i])
                total += curr
            
            curr = heights[p]
            for i in range(p+1,n):
                curr = min(curr,heights[i])
                total += curr
            
            ans = max(ans, total)
        
        return ans


class ListNode:
    def __init__(self,val=0):
        self.val = val
        self.next = None

def rev_list(head: ListNode) -> ListNode:
    prev = None
    curr = head
    
    while curr is not None:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
        
    return prev     

l = ListNode()


# circular and clock-wise direction

# queue = []
# n=5
# k=2


# for i in range(1,n+1):
#     queue.append(i)

# while len(queue) > 1:
#     for i in range(k-1):
#         queue.append(queue.pop(0))
    
#     queue.pop(0)

# print(queue[0])


# Problem: Given a queue, move its first element to the end.
def rotation_queue_first(n):
    queue = []
    for i in range(1,n+1):
        queue.append(i)
    
    first = queue.pop(0)
    queue.append(first)
    
    return queue

# print(rotation_queue_first(5))
    
# Problem: Rotate the array to the right by k positions.
def rotation_queue_right_k(n,k):
    queue = []
    
    for i in range(1,n+1):
        queue.append(i)
    
    for i in range(k):
        last = queue.pop()
        print(last)
        queue.insert(0,last)
    
    return queue

# print(rotation_queue_right_k(5,2))

from collections import deque

def rotation_josephus_game(n,k):
    queue = deque(range(1,n+1))
    

    while len(queue) >1:
        for i in range(k-1):
            queue.append(queue.popleft())
        
        queue.popleft()
    
    return queue[0] 
# print(rotation_josephus_game(6,3))

class Solution:
    def firstUniqChar(self, s: str) -> int:
        arr = {}

        for i in range(len(s)):
            if s[i] in arr:
                arr[s[i]] +=1
            else:
                arr[s[i]] =1

        for i in range(len(s)):
            if arr[s[i]] == 1:
                return i
                break
        return -1
        
    
def summRanges(nums):
    res = []
    start = 0
    
    for i in range(len(nums)):
        if i == len(nums) -1 or nums[i] + 1 != nums[i+1]:
            if start == i:
                res.append(str(nums[start]))
            else:
                res.append(f"{nums[start]}->{nums[i]}")
            start = i + 1
    return res

nums = [0, 1, 2, 4, 5, 7]

# print(summRanges(nums))


def countVowels(str):
    count = 0
    for char in str:
        if char in "aeiouAEIOU":
            count += 1 
    return count

str = "javascript"
# print(countVowels(str))


def largestElement(nums):
    largest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
    return largest

# nums = [10, 25, 5, 40, 15]
# print(largestElement(nums))

# def smallestElement(nums):
#     smallest = nums[0]
#     for num in nums:
#         if smallest > num:
#             smallest = num
        
#     return smallest
# nums = [8, 3, 12, 1, 9]
# print(smallestElement(nums))

# def revArray(nums):
#     left = 0
#     right = len(nums) - 1
    
#     while(left<right):
#         nums[left],nums[right] = nums[right],nums[left]
#         left += 1
#         right -=1
        
#     return nums
    
# nums = [1,2,3,4,5]
# print(revArray(nums))


# def checkPallindrome(s):
#     left = 0
#     right = len(s) - 1
#     is_pallindrome = True
#     while left < right:
#         if s[left] != s[right]:
#             is_pallindrome = False
#         left += 1
#         right -= 1
    
#     return is_pallindrome
            
# s = "madam"
# print(checkPallindrome(s))

# def pair_sum(nums,target):
#     left = 0
#     right = len(nums) - 1
    
#     while(left<right):
#         total = nums[left] + nums[right]
#         if total == target:
#             return [nums[left], nums[right]]
#             break
#         elif total < target:
#             left += 1
#         else:
#             right -= 1
        

# nums = [1, 2, 4, 6, 8, 9]
# target = 10
# print(pair_sum(nums,target))


# def move_zeros_end(nums):
#     left = 0
#     for right in range(len(nums)):
#         if nums[right] != 0:
#             nums[left],nums[right] = nums[right],nums[left]
#             left += 1
#     return nums
            
# nums = [0, 1, 0, 3, 12]
# print(move_zeros_end(nums))

# org_str = "babad"
# longest = ""
# for i in range(len(org_str)):
#     for j in range(i+1, len(org_str)+1):
#         sub = org_str[i:j]
#         if sub == sub[::-1]:
#             # print("pallindrome")
#             if len(sub) > len(longest):
#                 longest = sub
        
# print(longest)


# class Solution:
#     def diffWaysToCompute(self, expression: str) -> list[int]:

#         operator = "*/-+"

#         def calculate(x):
#             if x.isdigit():
#                 return [int(x)]

#             results = []

#             for i, char in enumerate(x):
#                 if char in operator:
#                     left = x[:i]
#                     op = char
#                     right = x[i+1:]

#                     left_results = calculate(left)
#                     right_results = calculate(right)

#                     for l in left_results:
#                         for r in right_results:

#                             if op == "+":
#                                 results.append(l + r)

#                             elif op == "-":
#                                 results.append(l - r)

#                             elif op == "*":
#                                 results.append(l * r)

#                             elif op == "/":
#                                 results.append(int(l / r))

#             return results





# #initial
# for i in range(n):
#     bulbs.append(toggle)
# print("initial :",bulbs)

# #round-1
# for i in range(n):
#     bulbs[i] = not bulbs[i]
# print("round-1 :",bulbs)

# #round-2
# for i in range(1,n,2):
#     bulbs[i] = not bulbs[i]
# print("round-2 :",bulbs)

# #round-3
# for i in range(2,n,3):
#     bulbs[i] = not bulbs[i]
# print("round-3 :",bulbs)

# bulbs = []
# toggle = False
# n = 5

# for i in range(n):
#     bulbs.append(toggle)

# for round_num in range(1,n+1):
#     for bulb in range(round_num,n+1,round_num):
#         bulbs[bulb-1] = not bulbs[bulb-1]
# print(bulbs)
# print(sum(bulbs))


# s = "iloveleetcode"
# words = ["i","love","leetcode","apples"]
# res = ""
# for i in words:
#     res = res + i
#     rev = "".join(res)

# print(rev==s)

# bulbs = [10,30,20,10]
# freq = {}
# output = []
# # count = 0
# for i in range(len(bulbs)):
#     if bulbs[i] not in freq:
#         freq[bulbs[i]] = 1
#     else:
#         freq[bulbs[i]] += 1

# for bulb in freq:
#     if freq[bulb]%2 == 1:
#         output.append(bulb)


# Example 1:

# Input: nums = [3,2,3]
# Output: 3
# Example 2:

# Input: nums = [2,2,1,1,1,2,2]
# Output: 2

# class Solution:
#     def majorityElement(self, nums: list[int]) -> int:
#         candidate = None
#         count = 0
        
#         for num in nums:
#             if count == 0:
#                 candidate = num
#             if num == candidate:
#                 count += 1
#             else:
#                 count -= 1
#         return candidate

# res = Solution()
# nums = [2,2,1,1,1,2,2]
# print(res.majorityElement(nums))


# class Solution:
#     def runningSum(self, nums: list[int]) -> list[int]:
#         total = 0
#         output =[] 
#         for i in range(len(nums)):
#             total += nums[i]
#             output.append(total)
#         return output
# res = Solution()
# nums = [1,1,1,1,1]
# print(res.runningSum(nums))

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        for edge in edges:
            print(edge)