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


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count = {}

        for char in magazine:
            if char in count: 
                count[char] += 1
            else:
                count[char] = 1

        for char in ransomNote:
            if char in count:
                count[char] -= 1

                if count[char] < 0:
                    return False 
            else:
                return False
        return True

arr = [1,3,4,5]
k = 2
found = False
# for i in range(len(arr)):
#   # print("1", arr[i])
#   for j in range(i, len(arr)):
#     if k == arr[i] + arr[j]:
#       print(arr[i], arr[j])
#       found = True
# if not found:
#     print("no logic")


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        for i in range(len(grid)):
            print(grid[i])

grid = [[1,3,1],[1,5,1],[4,2,1]]

# new_print = Solution()
# new_print.minPathSum(grid)


nums = [1,1,0,1,1,1,0]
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

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        arr_of_ones = []
        temp = []

        for i in nums:
            if i == 1:
                temp.append(i)
            else:
                if temp:
                    arr_of_ones.append(temp)
                    temp = []
        if temp:
            arr_of_ones.append(temp)

        if len(arr_of_ones) == 0:
            return 0
        data = len(max(arr_of_ones))

        return data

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



class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        new_list = []
        for i in nums:
            if i != val:
                new_list.append(i)
            
        return new_list

new_print = Solution()
nums = [0,1,2,2,3,0,4,2]
val = 2
print(new_print.removeElement(nums,val))

