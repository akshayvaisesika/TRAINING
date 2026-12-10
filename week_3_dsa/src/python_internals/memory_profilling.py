'''sys.getsizeof()'''
# import sys

# a='hello world'
# b=[10,20,30,40,50]

# print(sys.getsizeof(a))
# print(sys.getsizeof(b))
# print(sys.getsizeof(b[0]))
# print(sys.getsizeof(b[1]))
# print(sys.getsizeof(b[0]))
# print(sys.getsizeof(b[0]))


'''tracemalloc'''

# import tracemalloc

# tracemalloc.start()

# numbers = [i for i in range(100000)]

# current, peak = tracemalloc.get_traced_memory()

# print(f"Current memory: {current / 1024} KB")
# print("Peak memory:", peak / 1024, "KB")

# tracemalloc.stop()


# Compare list vs generator memory

# import tracemalloc

# tracemalloc.start()

# numbers = [i for i in range(1000000)]

# current, peak = tracemalloc.get_traced_memory()

# print("List memory:", current / (1024 * 1024), "MB")

# tracemalloc.stop()


# import tracemalloc
# tracemalloc.start()
# numbers = (i for i in range(1000000))
# current, peak = tracemalloc.get_traced_memory()
# print("Generator memory:", current / (1024 * 1024), "MB")
# tracemalloc.stop()


'''snapshot'''

# import tracemalloc

# tracemalloc.start()

# numbers = [i for i in range(100000)]
# gen_0 = (i for i in range(100000))
# names = ["Python"] * 50000

# snapshot = tracemalloc.take_snapshot()

# for stat in snapshot.statistics("lineno")[:5]:
#     print(stat)

# tracemalloc.stop()




