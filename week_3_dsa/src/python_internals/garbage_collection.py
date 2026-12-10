# # import gc
# # import sys
# # class Student:
# #     pass

# # a = Student()
# # b = Student()

# # a.friend = b
# # b.friend = a

# # print(sys.getrefcount(a))
# # print(sys.getrefcount(b))


# # print("GC enabled:", gc.isenabled())

# # del a
# # del b

# # print("Garbage collected:", gc.collect())


# values = [1, 2, 3]

# it = iter(values)

# for x in it:
#     print(x)

# print(next(it))