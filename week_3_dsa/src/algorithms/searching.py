
'''LINEAR SEARCHING'''

# pos=-1
# def search(list,n):
#     i=0
#     while i<len(list):
#         if list[i]==n:
#             globals() ['pos'] = i
#             return 1
#         i=i+1
        
#     return -1

# list = [74, 12, 89, 3, 45, 91, 27, 68, 14, 33, 82, 5, 56, 19, 77, 38, 64, 9, 51, 22]
# n=3

# if search(list,n):
#     print("found",pos)
# else:
#     print("not found")    



# pos=-1
# def search(list,target):
#     for i in range(len(list)):
#         if list[i]==target:
#             globals()['pos']=i
#             return 1
        
#     return-1

# list = [74, 12, 89, 3, 45, 91, 27, 68, 14, 33, 82, 5, 56, 19, 77, 38, 64, 9, 51, 22]
# target=(int(input("Enter the Element to search : ")))

# if search(list,target):
#     print("Element found at",pos+1)
# else:
#     print("Not found")



'''BINARY SEARCHING'''
# pos=-1
# def search(list,target):
#     lower=0
#     upper=len(list)-1

#     while lower<=upper:
#         mid=(lower+upper)//2
        
#         if list[mid]==target:
#             globals()['pos']=mid
#             return True
#         else:
#             if list[mid]<target:
#                 lower=mid+1
#             else:
#                 upper=mid-1
      
        
# list = [3, 5, 9, 12, 14, 19, 22, 27, 33, 38, 45, 51, 56, 64, 68, 74, 77, 82, 89, 91]
# target=(int(input("Enter the Element to search : ")))

# if search(list,target):
#     print("Element found at",pos+1)
# else:
#     print("Not found")


