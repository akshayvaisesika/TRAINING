'''Bubble sort:'''
#ascending order

# def sort(list):
#     for i in range(len(list)-1):
#         for j in range(len(list)-1-i):
#             if list[j]>list[j+1]:
#                 temp=list[j]
#                 list[j]=list[j+1]
#                 list[j+1]=temp
#             print(list)    

# list = [100,40,10,30,20,70]
# sort(list)
# print(list)



'''SELECTION SORT'''

# def sort(list):
#     for i in range(len(list)):
#         minpos=i
#         for j in range(i,len(list)):
#             if list[j]<list[minpos]:
#                 minpos=j

#             temp=list[i]
#             list[i]=list[minpos]
#             list[minpos]=temp


# list = [74, 12, 89, 3, 45, 91, 27, 68, 14, 33, 82, 5, 56, 19, 77, 38, 64, 9, 51, 22]
# sort(list)
# print(list)


'''INSERTION SORT'''

# def sort(list):
#     for i in range(1,len(list)):
#         for j in range(i,0,-1):
#             if list[j-1]>list[j] and j>0:
#                 temp=list[j]
#                 list[j]=list[j-1]
#                 list[j-1]=temp
#             else:
#                 break


# list = [74, 12, 89, 3, 45, 91, 27, 68, 14, 33, 82, 5, 56, 19, 77, 38, 64, 9, 51, 22]
# sort(list)
# print(list)




'''MERGE SORT'''

def merge_sort(list):
    if len(list)<=1:
        return list
    else:
        left= list[len(list)//2:]
        right=list[:len(list)//2]

        left = merge_sort(left)
        right = merge_sort(right)

        return merge(left,right)

def merge(left,right):
    result=[]
    i=0
    j=0

    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

list = [74, 12, 89, 3, 45, 91, 27, 68, 14, 33, 82, 5, 56, 19, 77, 38, 64, 9, 51, 22]
sorted_list=merge_sort(list)
print(sorted_list)


'''QUICK SORT'''

# def quick_sort(list):
#     if len(list)<1:
#         return list
#     else:
#         pivot=list.pop()
#         items_greater=[]
#         items_lower=[]

#         for i in list:
#             if i<pivot:
#                 items_lower.append(i)
#             if i>pivot:
#                 items_greater.append(i)
#     return quick_sort(items_lower) + [pivot] + quick_sort(items_greater)

# list = [74, 12, 89, 3, 45, 91, 27, 68, 14, 33, 82, 5, 56, 19, 77, 38, 64, 9, 51, 22]
# sorted_list = quick_sort(list)
# print(sorted_list)