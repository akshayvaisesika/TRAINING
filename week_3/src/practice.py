from src.data_structures.singly_linked_list import LinkedList, find_middle

ll = LinkedList([10, 20, 30, 40, 50])
ll.display()
print("Middle:", find_middle(ll.head).data)
