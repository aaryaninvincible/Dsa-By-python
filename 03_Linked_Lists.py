# Module 2: Basic Data Structures - Linked Lists

"""
A linked list is a linear data structure where elements are not stored at contiguous
memory locations. Instead, elements are stored in 'nodes', and each node points to the next.

This structure allows for efficient insertions and deletions because you only need to
update the 'next' pointers of the surrounding nodes, without shifting the entire list.
However, it makes accessing an element by index an O(n) operation, as you have to
traverse the list from the beginning.

Let's build a simple singly linked list.
"""

# 1. The Node Class
# Each element in a linked list is a Node.
# A node has two parts:
# - The data it holds.
# - A pointer (or reference) to the next node in the sequence.
class Node:
    def __init__(self, data):
        self.data = data  # The value stored in the node
        self.next = None  # The reference to the next node, initially None


# 2. The LinkedList Class
# This class will manage the nodes and provide methods to manipulate the list.
class LinkedList:
    def __init__(self):
        # The 'head' is a reference to the very first node in the list.
        # An empty list has a head of None.
        self.head = None

    # 3. Core Operations

    def append(self, data):
        """
        Add a new node with the given data to the END of the list.
        Time Complexity: O(n) - because we may have to traverse the whole list
        to find the last node.
        """
        new_node = Node(data)

        # If the list is empty, the new node becomes the head.
        if self.head is None:
            self.head = new_node
            return

        # Otherwise, traverse to the end of the list.
        last_node = self.head
        while last_node.next:
            last_node = last_node.next

        # Set the 'next' of the current last node to our new node.
        last_node.next = new_node

    def prepend(self, data):
        """
        Add a new node with the given data to the BEGINNING of the list.
        Time Complexity: O(1) - because we only need to adjust the head.
        """
        new_node = Node(data)
        new_node.next = self.head  # The new node points to the old head.
        self.head = new_node      # The new node becomes the new head.

    def delete(self, data):
        """
        Remove the first node containing the specified data.
        Time Complexity: O(n) - because in the worst case, we might have to
        traverse the entire list to find the node to delete.
        """
        # If the list is empty, there's nothing to do.
        if self.head is None:
            return

        # If the head node itself holds the data to be deleted.
        if self.head.data == data:
            self.head = self.head.next
            return

        # Search for the node to be deleted, keeping track of the previous node.
        current_node = self.head
        while current_node.next and current_node.next.data != data:
            current_node = current_node.next

        # If the data was found, `current_node.next` is the node to be deleted.
        if current_node.next:
            # Unlink the node from the linked list.
            current_node.next = current_node.next.next
        else:
            # The data was not found in the list.
            print(f"Data '{data}' not found in the list.")


    def display(self):
        """
        A helper method to print the contents of the list.
        """
        elements = []
        current_node = self.head
        while current_node:
            elements.append(str(current_node.data))
            current_node = current_node.next
        print(" -> ".join(elements))


# 4. Using the LinkedList
print("--- Linked List Demonstration ---")
llist = LinkedList()

print("
Appending elements 10, 20, 30:")
llist.append(10)
llist.append(20)
llist.append(30)
llist.display()  # Expected: 10 -> 20 -> 30

print("
Prepending element 5:")
llist.prepend(5)
llist.display()  # Expected: 5 -> 10 -> 20 -> 30

print("
Deleting element 20:")
llist.delete(20)
llist.display()  # Expected: 5 -> 10 -> 30

print("
Deleting head element 5:")
llist.delete(5)
llist.display()  # Expected: 10 -> 30

print("
Attempting to delete a non-existent element (99):")
llist.delete(99)
llist.display()  # Expected: 10 -> 30


"""
Summary of Linked Lists vs. Python Lists (Arrays)

| Feature             | Linked List                 | Python List (Dynamic Array)   |
|---------------------|-----------------------------|-------------------------------|
| **Access by Index** | O(n) - Slow                 | O(1) - Fast                   |
| **Insertion/Deletion**| O(1) if at head/tail*       | O(n) - Slow (requires shift)  |
| **(at beginning)**  | O(1) - Fast                 | O(n) - Slow                   |
| **(in middle)**     | O(n) to find, O(1) to change| O(n) to find, O(n) to change  |
| **(at end)**        | O(n) to find, O(1) to change| Amortized O(1) - Fast         |
| **Memory Usage**    | Higher (needs extra space   | Lower (more compact)          |
|                     | for pointers)               |                               |

*For a basic singly linked list, append (at tail) is O(n). It can be made O(1)
if we also keep a pointer to the `tail` node. Doubly linked lists also offer
more efficient deletions.

Next, we will look at Stacks and Queues.
"""

print("
End of Lesson 3.")
