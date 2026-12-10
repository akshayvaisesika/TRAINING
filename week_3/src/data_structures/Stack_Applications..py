# # # '''QUESTION-1'''
# Create an empty stack.
# Traverse the expression character by character.
# If the character is an opening bracket, push it onto the stack.
# If it is a closing bracket:
# - Check whether the stack is empty.
# - Pop the top opening bracket.
# - Check whether the opening and closing brackets match.
# At the end, if the stack is empty, the expression is balanced.

# def is_balanced(expression):

#     stack=[]

#     pairs={')':'(',
#            ']':'[',
#            '}':'{'}

#     for i in expression:
#         if i in '([{':
#             stack.append(i)

#         elif i in ']})':
#             if not stack:
#                 return False

#             top=stack.pop()

#             if top !=pairs[i]:
#                 return False
            
#     return len(stack)==0
        
            
# print(is_balanced("((()))"))
# print(is_balanced("({[]})"))
# print(is_balanced("((())"))
# print(is_balanced(")("))


#  '''QUESTION 2 - Reverse a String'''

# def reversing(text):
#     stack=[]
#     for i in text:
#         stack.append(i)

#     rev=""

#     while stack:
#         rev += stack.pop()

#     return rev

# print(reversing('akshay'))


# '''QUESTION 3 - Next Greater Element (NGE)'''

# def greater_ele(numbers):
#     result=[]

#     for i in range(len(numbers)):
#         greater=-1
#         for j in range(i+1,len(numbers)):
#             if numbers[i]<numbers[j]:
#                 greater=numbers[j]
#                 break
#         result.append(greater)
#     return result

# print(greater_ele([3, 7, 1, 5, 9]))


'''OPTIMIZED'''

def next_greater(numbers):

    result = [-1] * len(numbers)
    stack = []

    for i in range(len(numbers)):

        while stack and numbers[i] > numbers[stack[-1]]:

            index = stack.pop()
            result[index] = numbers[i]

        stack.append(i)

    return result


numbers = [4, 2, 6, 1, 8]

print(next_greater(numbers))
