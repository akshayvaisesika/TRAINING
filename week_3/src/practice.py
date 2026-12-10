pos=-1
def search(list,target):
    for i in range(len(list)):
        if list[i]==target:
            globals()['pos']=i
            return True

list=[1,2,3,4,7,9,10,27,49]
target=10

if search(list,target):
    print('element found at index ',pos)
else:
    print("not found")
