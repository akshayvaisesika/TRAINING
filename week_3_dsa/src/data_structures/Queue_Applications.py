'''APPLICATION 1'''
# from collections import deque

# def generate_binary(n):
#     queue = deque(["1"])
#     result = []

#     while len(result) < n:
#         current = queue.popleft()
#         result.append(current)

#         queue.append(current + "0")
#         queue.append(current + "1")

#     return result

# print(generate_binary(7))


'''APPLICATION-2'''

# from collections import deque

# def first_non_repeating(text):
#     queue=deque()
#     frequency={}
#     result=""

#     for i in text:
#         frequency[i]= frequency.get(i,0)+1
#         queue.append(i)

#         while queue and frequency[queue[0]] > 1:
#             queue.popleft()

#         if queue:
#             result +=queue[0]

#         else:
#             result +='#'

#     return result


# print(first_non_repeating('aabcbdced'))




'''APPLICATION-3 PALLINDROME'''

# from collections import deque

# def pallindrome(text):
#     queue = deque(text)

#     while len(queue)>1:
#         if queue.popleft() != queue.pop():
#             return "is not palindrome"

#     return 'pallindrome'

# print(pallindrome('mom'))
# print(pallindrome('hello'))


'''Next topic: Sliding Window Maximum using Deque'''

#using loops

# def sliding_window(numbers,k):
#     result=[]

#     for i in range(len(numbers)-k + 1):
#         window=numbers[i:i+k]
#         result.append(max(window))

#     return result

# print(sliding_window([1,2,3,4,5,6],3))




from collections import deque

def sliding_max(numbers, k):
    queue = deque()
    result = []

    for i in range(len(numbers)):

        # Remove indices outside the window
        if queue and queue[0] <= i - k:
            queue.popleft()

        # Maintain decreasing order
        while queue and numbers[queue[-1]] <= numbers[i]:
            queue.pop()

        # Add current index
        queue.append(i)

        # Store maximum after first window
        if i >= k - 1:
            result.append(numbers[queue[0]])

    return result


numbers = [4, 2, 7, 1, 8, 3]
print(sliding_max(numbers, 3))
