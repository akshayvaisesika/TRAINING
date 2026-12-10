import json
import os

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "linked_list_data.json"
)


class Node:
    """Create an individual node."""
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly Linked List implementation."""

    def __init__(self, values=None):
        self.head = None
        if values:
            self.from_list(values)

    # Helper: Build linked list directly from a Python list
    def from_list(self, values):
        self.head = None
        if not values:
            return
        self.head = Node(values[0])
        current = self.head
        for val in values[1:]:
            current.next = Node(val)
            current = current.next

    # Helper: Convert linked list back to a Python list
    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    # Persistence: Save nodes to disk
    def save_to_file(self, filename=DATA_FILE):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.to_list(), f)

    # Persistence: Load nodes from disk
    def load_from_file(self, filename=DATA_FILE):
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as f:
                self.from_list(json.load(f))

    # 1. Traversing / Displaying the linked list
    def display(self):
        if self.head is None:
            print("Linked List is empty")
            return

        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    # 2. Insert at the beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        print(f"{data} inserted at the beginning")

    # 3. Insert at the end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            print(f"{data} inserted at the end")
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node
        print(f"{data} inserted at the end")

    # 4. Insert at a specific position (zero-based indexing)
    def insert_position(self, data, position):
        if position < 0:
            raise IndexError("Position out of range")

        new_node = Node(data)

        if position == 0:
            new_node.next = self.head
            self.head = new_node
            print(f"{data} inserted at position {position}")
            return

        current = self.head
        for i in range(position - 1):
            if current is None:
                raise IndexError("Position out of range")
            current = current.next

        if current is None:
            raise IndexError("Position out of range")

        new_node.next = current.next
        current.next = new_node
        print(f"{data} inserted at position {position}")

    # 5. Delete from the beginning
    def delete_beginning(self):
        if self.head is None:
            print("Linked List is empty")
            return

        deleted_value = self.head.data
        self.head = self.head.next
        print(f"Deleted: {deleted_value}")

    # 6. Delete from the end
    def delete_end(self):
        if self.head is None:
            print("Linked List is empty")
            return

        if self.head.next is None:
            deleted_value = self.head.data
            self.head = None
            print(f"Deleted: {deleted_value}")
            return

        current = self.head
        while current.next.next is not None:
            current = current.next

        deleted_value = current.next.data
        current.next = None
        print(f"Deleted: {deleted_value}")

    # 7. Delete from a specific position (zero-based indexing)
    def delete_position(self, position):
        if position < 0 or self.head is None:
            raise IndexError("Position out of range")

        if position == 0:
            deleted_value = self.head.data
            self.head = self.head.next
            print(f"Deleted: {deleted_value}")
            return

        current = self.head
        for i in range(position - 1):
            if current is None or current.next is None:
                raise IndexError("Position out of range")
            current = current.next

        if current.next is None:
            raise IndexError("Position out of range")

        deleted_value = current.next.data
        current.next = current.next.next
        print(f"Deleted: {deleted_value}")

    # 8. Search for an element
    def search(self, target):
        current = self.head
        position = 0

        while current is not None:
            if current.data == target:
                return position
            current = current.next
            position += 1

        return -1


# REVERSING THE LINKED LIST
def reverse_linked_list(head):
    previous = None
    current = head

    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous


# FINDING THE MIDDLE NODE
def find_middle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow


# FINDING THE Nth NODE FROM THE END
def nth_from_end(head, n):
    first = head
    second = head

    for i in range(n):
        if first is None:
            return None
        first = first.next

    while first is not None:
        first = first.next
        second = second.next

    return second


# CYCLE DETECTION
def detect_cycle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False


# ==========================================
# MAIN PROGRAM (AUTO-SAVES TO DISK)
# ==========================================
if __name__ == "__main__":
    linked_list = LinkedList()
    linked_list.load_from_file()

    if linked_list.head is not None:
        print("Loaded saved list:")
        linked_list.display()

    while True:
        print("\n========== LINKED LIST OPERATIONS ==========")
        print("1. Display Linked List")
        print("2. Insert at Beginning")
        print("3. Insert at End")
        print("4. Insert at Specific Position")
        print("5. Delete from Beginning")
        print("6. Delete from End")
        print("7. Delete from Specific Position")
        print("8. Search an Element")
        print("9. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                linked_list.display()

            elif choice == 2:
                data = int(input("Enter the value: "))
                linked_list.insert_beginning(data)
                linked_list.save_to_file()

            elif choice == 3:
                data = int(input("Enter the value: "))
                linked_list.insert_end(data)
                linked_list.save_to_file()

            elif choice == 4:
                data = int(input("Enter the value: "))
                position = int(input("Enter the position: "))
                linked_list.insert_position(data, position)
                linked_list.save_to_file()

            elif choice == 5:
                linked_list.delete_beginning()
                linked_list.save_to_file()

            elif choice == 6:
                linked_list.delete_end()
                linked_list.save_to_file()

            elif choice == 7:
                position = int(input("Enter the position: "))
                linked_list.delete_position(position)
                linked_list.save_to_file()

            elif choice == 8:
                target = int(input("Enter the value to search: "))
                result = linked_list.search(target)
                if result != -1:
                    print(f"Element found at position {result}")
                else:
                    print("Element not found")

            elif choice == 9:
                linked_list.save_to_file()
                print("Saved and exiting Linked List Program...")
                break

            else:
                print("Invalid choice. Please select 1-9.")

        except ValueError:
            print("Please enter a valid number.")

        except IndexError as error:
            print(error)