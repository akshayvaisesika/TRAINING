'''BREADTH-FIRST SEARCH'''

# from collections import deque

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None

# def level_order(root):
#     if root is None:
#         return []

#     queue = deque([root])
#     result = []

#     while queue:
#         current = queue.popleft()
#         result.append(current.data)

#         if current.left:
#             queue.append(current.left)
#         if current.right:
#             queue.append(current.right)

#     return result

# root = Node(1)
# root.left = Node(2)
# root.right = Node(3)
# root.left.left = Node(4)
# root.left.right = Node(5)

# print(level_order(root))  # Output: [1, 2, 3, 4, 5]





'''DEPTH-FIRST SEARCH'''

'''PREOREDER TRAVERSAL'''
# def preorder(root):
#     if root is None:
#         return

#     print(root.data)
#     preorder(root.left)
#     preorder(root.right)


'''INORDER TRAVERSAL'''
# def preorder(root):
#     if root is None:
#         return
    
#     preorder(root.left)
#     print(root.data)
#     preorder(root.right)

'''POSTORDER TRAVERSAL'''
# def preorder(root):
#     if root is None:
#         return
    
#     preorder(root.left)
#     preorder(root.right)
#     print(root.data)

'''Binary Search Tree (BST) – Searching.'''
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Create the BST
root = Node(50)

root.left = Node(30)
root.right = Node(70)

root.left.left = Node(20)
root.left.right = Node(40)

root.right.left = Node(60)
root.right.right = Node(80)

# DISPLAY FUNCTION
def display(root, level=0):
    if root is None:
        return

    display(root.right, level + 1)

    print("    " * level + str(root.data))

    display(root.left, level + 1)


# Search function
# def search(root, target):

#     if root is None:
#         return False

#     if root.data == target:
#         return True

#     elif target < root.data:
#         return search(root.left, target)

#     else:
#         return search(root.right, target)


# # Test
# print(search(root, 60))   # True
# print(search(root, 100))  # False


# INSERTING 

# def insert(root, value):

#     if root is None:
#         return Node(value)

#     if value < root.data:
#         root.left = insert(root.left, value)

#     elif value > root.data:
#         root.right = insert(root.right, value)

#     return root


# root = insert(root, 25)
# root= insert(root,100)


# DELETION
# def delete(root, value):

#     if root is None:
#         return None

#     # Find the node
#     if value < root.data:
#         root.left = delete(root.left, value)

#     elif value > root.data:
#         root.right = delete(root.right, value)

#     else:
#         # Case 1: No children
#         if root.left is None and root.right is None:
#             return None

#         # Case 2: Only right child
#         elif root.left is None:
#             return root.right

#         # Case 2: Only left child
#         elif root.right is None:
#             return root.left

#         # Case 3: Two children
#         successor = root.right

#         while successor.left:
#             successor = successor.left

#         root.data = successor.data
#         root.right = delete(root.right, successor.data)

#     return root



# root = delete(root, 50)
# display(root)



# MINMAX 
# def find_min(root):
#     if root is None:
#         return None

#     current = root

#     while current.left:
#         current = current.left

#     return current.data


# def find_max(root):
#     if root is None:
#         return None

#     current = root

#     while current.right:
#         current = current.right

#     return current.data



# HEIGHT OF THE TREE

# def tree_height(root):

#     if root is None:
#         return -1

#     left_height = tree_height(root.left)
#     right_height = tree_height(root.right)

#     return 1 + max(left_height, right_height)



# IDENTICAL TREES

# def identical(root1,root2):

#     if root1 is None and root2 is None :
#         return True

#     if root1 is None or root2 is None:
#         return False

#     if root1 != root2:
#         return False

# return(
#     identical(root1.left,root2.left)
#     and identical(root1.right,root2.right)
    # )



# SYMMETRIC TREES

# def is_mirror(left,right):
#     if left is None and right is None:
#         return True

#     if left is None or right is None:
#         return False

#     if left != right:
#         return False

# def symmetric(root):
#     if root is None:
#         return True

# return is_mirror(root.left , root.right)
    

# CHECK TREE BALANCED OR NOT

# def is_balanced(root):
#     if root is None:
#         return True

#     left_height = tree_height(root.left)
#     right_height = tree_height(root.right)

#     if abs(left_height - right_height) > 1:
#         return False

#     return is_balanced(root.left) and is_balanced(root.right)


    

