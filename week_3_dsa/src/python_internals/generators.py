'''YIELD'''
# def numbers():
#     yield 5
#     yield 10
#     yield 15

# gen = numbers()

# print(next(gen))
# print(next(gen))



# def create():
#     for i in range(5):
#         yield i
# for j in create():
#     print(j)



'''SLOTS'''

# class Employee:
#     __slots__ = ("name", "age")

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# emp1 = Employee("Akshay", 25)

# print(emp1.name)
# print(emp1.age)


class Employee:
    __slots__=("emp_id","salary")
    def __init__(self, emp_id, salary):
        self.emp_id = emp_id
        self.salary = salary

employees = []

for i in range(100000):
    employees.append(Employee(i, 30000))
    