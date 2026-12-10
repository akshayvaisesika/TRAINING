'''STACK'''

# stack = []

# # PUSH
# stack.append(10)
# stack.append(20)
# stack.append(30)

# # PEEK
# print(stack[-1])  # 30

# # POP
# stack.pop()

# print(stack)      # [10, 20]



'''QUEUE'''

# from collections import deque

# queue=deque()

# queue.append(10)
# queue.append(20)
# queue.append(30)

# queue.pop()
# queue.popleft()

# queue.append(40)
# queue.append(35)

# print(queue)
# print('front',queue[0])




'''CIRCULAR QUEUE'''


# class CircularQueue:

#     def __init__(self, capacity):
#         self.capacity = capacity
#         self.queue = [None] * capacity
#         self.front = 0
#         self.rear = -1
#         self.size = 0

#     def enqueue(self, value):
#         if self.size == self.capacity:
#             print("Queue is full")
#             return

#         self.rear = (self.rear + 1) % self.capacity
#         self.queue[self.rear] = value
#         self.size += 1

#     def dequeue(self):
#         if self.size == 0:
#             print("Queue is empty")
#             return

#         value = self.queue[self.front]
#         self.queue[self.front] = None
#         self.front = (self.front + 1) % self.capacity
#         self.size -= 1

#         return value


# cq = CircularQueue(3)

# cq.enqueue(10)
# cq.enqueue(20)
# cq.enqueue(30)

# print(cq.queue)

# print(cq.dequeue())
# print(cq.dequeue())

# cq.enqueue(40)
# cq.enqueue(50)


# print(cq.queue)


'''PRIORITY QUEUE'''
# import heapq

# pq = []

# heapq.heappush(pq, 40)
# heapq.heappush(pq, 10)
# heapq.heappush(pq, 30)
# heapq.heappush(pq, 20)

# print(pq[0])

# heapq.heappop(pq)

# print(pq[0])

# heapq.heappush(pq, 5)

# print(pq[0])



# import heapq

# pq = []

# heapq.heappush(pq, -10)
# heapq.heappush(pq, -50)
# heapq.heappush(pq, -30)

# print(-heapq.heappop(pq))
# print(pq)