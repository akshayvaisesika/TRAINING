'''METHOD-1 ASSIGNMENT (not a copy)'''
# a=[1,2,3]
# b=a
# b.append(4)

# print(a)
# print(b)

# '''METHOD-2 SHALLOW COPY'''
a=[1,2,3,4,5,6]
b= a.copy()
b.append(4)

print(a)
print(b)


# '''METHOD-3 DEEP COPY'''
# import copy
# a=[1,2,3]
'''a=[[1,2,3],[4,5,6]]'''
# b= copy.deepcopy(a)
# b.append(4)
'''b[0].append(4)'''

# print(a)
# print(b)