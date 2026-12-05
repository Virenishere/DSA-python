# Question: Given an array, print the first element, last element, and element at index 2
# arr = [10, 20, 30, 40, 50]
# print(arr[0]) #first element 
# print(arr[-1]) #last element
# print(arr[2]) #index of 2nd element

# Question: Given an array, perform these operations:
# 1. Add 60 at the end.
# 2. Add 5 at the beginning.
# 3. Insert 25 at index 2.
# arr = [10, 20, 30, 40, 50]
# arr.append(60)
# arr.insert(0,5) 
# arr.insert(2,25)
# print(arr)

# Question: Given an array:
# 1. Remove element 30.
# 2. Remove the last element.
# 3. Remove the element at index 1.
# arr = [10, 20, 30, 40, 50]
# arr.remove(30)
# arr.pop()
# del arr[1]
# print(arr)

# Question: Replace the following elements:
# - Index 0 with 100.
# - Index 2 with 300.
# - Last element with 500.
# arr = [10, 20, 30, 40, 50]
# arr[0] = 100
# arr[2] = 300
# arr[-1] = 500
# print(arr)

# Question: Find whether 30 exists in an array. If it exists, print its index. Otherwise, print Not Found.
# arr = [10, 20, 30, 40, 50]
# target = 30

# found = False
# for i in range(len(arr)):
#     if arr[i] == target:
#         print("Found element at index:", i)
#         found = True
#         break

# if not found:
#     print("Not found")

# Question: Print every element of an array and calculate how many elements it contains.
# arr = [10, 20, 30, 40, 50]
# count = 0

# for i in range(len(arr)):
#     print(arr[i])
#     count += 1

# print("Total elements:", count)

# Question: Calculate the sum and average of all elements without using sum().
# arr = [10, 20, 30, 40, 50]
# sum = 0

# for i in range(len(arr)):
#     sum += arr[i]
    
# avg = sum/len(arr)

# print("Sum is:", sum)
# print("Avg is:", avg)

# Question: Reverse an array without using reverse() or slicing.
# arr = [10, 20, 30, 40, 50]

# for i in range(len(arr)//2):
#     temp = arr[i]
#     arr[i] = arr[-1-i]
#     arr[-1-i] = temp    
# print(arr)

# left = 0
# right = len(arr) - 1

# while left < right:
#     arr[left] , arr[right] = arr[right], arr[left]
#     left += 1
#     right -= 1
# print(arr)

# Question: Find the largest and smallest elements without using max() or min().
# arr = [45, 12, 89, 34, 7, 100]
# min = arr[0]
# max = arr[0]
# for i in range(len(arr)):
#     if max < arr[i]:
#         max = arr[i]
#     else:
#         min = arr[i]
# print(max,min)


# Question: Remove duplicate elements while preserving the original order.
arr = [10, 20, 10, 30, 20, 40, 30]
res = []
for i in range(len(arr)):
    if arr[i] not in res:
        res.append(arr[i])
print(res)