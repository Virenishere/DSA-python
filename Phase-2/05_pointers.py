# Question 1: Understand two pointers
# arr = [5, 10, 15, 20, 25]
# left = 0
# right = len(arr) - 1
# print(arr[left]) #5
# print(arr[right]) #25
# print(arr[left+1]) #10
# print(arr[right-1]) #20

# Question 2: Print array from both ends
# arr = [1, 2, 3, 4, 5, 6]
# left = 0
# right = len(arr) - 1
# while left < right:
#     print(arr[left],arr[right])
#     left += 1
#     right -= 1

# Question 3: Reverse an array
arr = [10, 20, 30, 40, 50]
left = 0 
right = len(arr)-1

while left < right:
    arr[left] , arr[right] = arr[right], arr[left]
    left += 1
    right -= 1
    
print(arr)
     