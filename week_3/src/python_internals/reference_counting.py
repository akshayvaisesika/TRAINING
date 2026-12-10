# import sys
# a=[10,20,30,40]
# print(sys.getrefcount(a))




# import sys
# a = [10, 20, 30]
# b = a

# print(sys.getrefcount(a))
# del a

# print(b)
# print(sys.getrefcount(b))




import sys
a = [10, 20, 30]
b = a

del a
del b

# print(sys.getrefcount(a))
print(sys.getrefcount(b))
