# Module 3: Stacks and Queues

"""
Stacks and Queues are abstract data types that are defined by the rules for adding
and removing elements. They can be implemented using various underlying structures,
like lists or linked lists.
"""

# 1. Stacks (LIFO - Last-In, First-Out)
#
# A stack follows the "Last-In, First-Out" principle. The last element added to the
# stack is the first one to be removed. Think of it like a stack of plates. You add
# a new plate to the top, and you also remove a plate from the top.
#
# The main operations are:
# - Push: Add an element to the top of the stack.
# - Pop: Remove the element from the top of the stack.
# - Peek (or Top): Look at the top element without removing it.

print("--- Stack Demonstration (using a Python list) ---")

# Python's `list` can be used as a stack.
# `append()` is the `push` operation (O(1)).
# `pop()` without an index is the `pop` operation (O(1)).
stack = []

print("
Pushing 10, 20, 30 onto the stack:")
stack.append(10)
stack.append(20)
stack.append(30)
print(f"Stack: {stack}")

print("
Peeking at the top element:")
top_element = stack[-1]
print(f"Top element is: {top_element}")
print(f"Stack is unchanged: {stack}")

print("
Popping an element:")
popped_element = stack.pop()
print(f"Popped element: {popped_element}")
print(f"Stack after pop: {stack}")

print("
Popping another element:")
popped_element = stack.pop()
print(f"Popped element: {popped_element}")
print(f"Stack after pop: {stack}")


# 2. Queues (FIFO - First-In, First-Out)
#
# A queue follows the "First-In, First-Out" principle. The first element added to
# the queue is the first one to be removed. Think of a checkout line at a store.
#
# The main operations are:
# - Enqueue: Add an element to the back of the queue.
# - Dequeue: Remove an element from the front of the queue.

# IMPORTANT: Using a Python `list` for a queue is INEFFICIENT.
# `list.pop(0)` is an O(n) operation because all other elements must be shifted.
# The correct and efficient way to implement a queue is to use `collections.deque`.

from collections import deque

print("
--- Queue Demonstration (using collections.deque) ---")

# `deque` stands for "double-ended queue". It's optimized for fast appends and pops
# from both ends.
# `append()` is our `enqueue` operation (O(1)).
# `popleft()` is our `dequeue` operation (O(1)).
queue = deque()

print("
Enqueuing 'Task 1', 'Task 2', 'Task 3':")
queue.append("Task 1")
queue.append("Task 2")
queue.append("Task 3")
print(f"Queue: {queue}")

print("
Processing a task (dequeuing):")
processed_task = queue.popleft()
print(f"Processed: {processed_task}")
print(f"Queue after dequeue: {queue}")

print("
Processing another task:")
processed_task = queue.popleft()
print(f"Processed: {processed_task}")
print(f"Queue after dequeue: {queue}")


"""
Stack Use Case: Reversing a String
"""
print("
--- Stack Use Case: Reverse a String ---")
def reverse_string(s):
    string_stack = []
    # Push all characters onto the stack
    for char in s:
        string_stack.append(char)

    reversed_s = ""
    # Pop all characters to get them in reverse order
    while string_stack:
        reversed_s += string_stack.pop()

    return reversed_s

original = "hello"
reversed_str = reverse_string(original)
print(f"Original string: {original}")
print(f"Reversed string: {reversed_str}")


"""
Queue Use Case: A Simple Printer Queue
"""
print("
--- Queue Use Case: Printer Queue ---")
printer_queue = deque()

printer_queue.append("Document1.pdf")
printer_queue.append("Photo.jpg")
printer_queue.append("Report.docx")

print(f"Printer queue: {printer_queue}")

while printer_queue:
    document_to_print = printer_queue.popleft()
    print(f"Printing: {document_to_print}...")
    # Simulate printing time
    # import time
    # time.sleep(1)
print("All documents printed.")


"""
Summary:
- Stack (LIFO): Use a plain `list`. `append()` to push, `pop()` to pop. Both are O(1).
- Queue (FIFO): Use `collections.deque`. `append()` to enqueue, `popleft()` to dequeue. Both are O(1).

Next, we will move to more advanced non-linear data structures, starting with Trees.
"""

print("
End of Lesson 4.")
