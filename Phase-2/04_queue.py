# from collections import deque

# queue = deque()

# # insert elements 
# queue.append(10)
# queue.append(20)
# queue.append(30)

# print(queue)

# queue.popleft()
# print(queue)

# print(queue[0])


# students --> queue
# sandwiches --> stack

students= [12,1,1,0,0,1]
sandwiches = [1,0,0,0,1,1]


from collections import deque
queue = deque()

for student in students:
    queue.append(student)

# print(queue.popleft()) left side element

for i in range(len(sandwiches)):
    if sandwiches[0] == queue[0]:
        print("yes")
        queue.popleft()
        sandwiches.pop(0)
    else:
        student = queue.popleft()
        queue.append(student)
            