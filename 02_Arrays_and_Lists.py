# Module 2: Basic Data Structures - Arrays and Lists

"""
In Python, the most common "array-like" data structure is the list.
A Python list is a dynamic array, which means it can grow and shrink in size.
It is a sequence of elements, and you can access elements by their index.
"""

# 1. Creating a List
# You can create a list with square brackets [].
my_list = [10, 20, 30, 40, 50]
print(f"Initial list: {my_list}")

# 2. Accessing Elements (O(1) - Constant Time)
# You can access any element by its index. Python lists are 0-indexed.
first_element = my_list[0]
third_element = my_list[2]
print(f"First element (at index 0): {first_element}")
print(f"Third element (at index 2): {third_element}")

# You can also use negative indexing to access elements from the end of the list.
last_element = my_list[-1]
second_to_last_element = my_list[-2]
print(f"Last element (at index -1): {last_element}")
print(f"Second to last element (at index -2): {second_to_last_element}")


# 3. List Operations

# Appending an element (Amortized O(1) - Constant Time on average)
# Adding an element to the end of the list.
my_list.append(60)
print(f"
List after appending 60: {my_list}")
# "Amortized" means that while most appends are very fast (O(1)), occasionally
# the list needs to resize itself to make more room, which is an O(n) operation.
# However, over many appends, the average time is constant.

# Inserting an element (O(n) - Linear Time)
# Inserting an element at a specific position requires shifting all subsequent elements.
my_list.insert(1, 15) # Insert the value 15 at index 1
print(f"List after inserting 15 at index 1: {my_list}")
# This is an O(n) operation because in the worst case (inserting at index 0),
# all 'n' elements need to be shifted to the right.

# Deleting an element by value (O(n) - Linear Time)
# To remove an element by its value, Python first needs to find it (which can take O(n) time).
my_list.remove(30)
print(f"List after removing the value 30: {my_list}")

# Deleting an element by index (O(n) - Linear Time)
# Similar to insertion, deleting an element requires shifting subsequent elements.
del my_list[3] # Delete the element at index 3
print(f"List after deleting the element at index 3: {my_list}")
# The `pop` method also removes an element by index and returns it.
# Popping from the end is O(1), but popping from anywhere else is O(n).
popped_element = my_list.pop(0)
print(f"Popped element from index 0: {popped_element}")
print(f"List after popping from index 0: {my_list}")


# 4. Slicing a List
# Slicing allows you to get a sub-list. The syntax is `my_list[start:stop:step]`.
# `start` is inclusive, `stop` is exclusive.
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"
Original numbers list: {numbers}")

# Get elements from index 2 up to (but not including) index 5
sub_list = numbers[2:5]
print(f"Slice from index 2 to 5: {sub_list}") # -> [2, 3, 4]

# Get elements from the beginning up to index 4
first_four = numbers[:4]
print(f"First four elements: {first_four}") # -> [0, 1, 2, 3]

# Get elements from index 6 to the end
from_index_six = numbers[6:]
print(f"From index 6 to the end: {from_index_six}") # -> [6, 7, 8, 9]

# Get a copy of the entire list
copy_of_list = numbers[:]
print(f"Copy of the list: {copy_of_list}")


# 5. Fixed-size arrays vs. Python's dynamic lists
#
# Traditional arrays (like in C++ or Java) have a fixed size. Once you declare an
# array of size 10, you cannot add an 11th element without creating a new, larger array.
#
# Python's `list` is a dynamic array. It automatically handles resizing. This makes it
# more flexible but can introduce a small performance overhead when it resizes.
#
# If you need a fixed-size array of a specific numeric type for performance reasons
# (e.g., scientific computing), you can use the `array` module.
import array

# Create an array of integers ('i' is the type code for signed integer)
my_array = array.array('i', [1, 2, 3, 4])
print(f"
Array from the 'array' module: {my_array}")
# my_array.append(5.0) # This would raise a TypeError because it's not an integer.

"""
Summary of List Time Complexities:
- Access by index: O(1)
- Append to end: Amortized O(1)
- Insert at index: O(n)
- Delete at index: O(n)
- Search for value: O(n)
- Slicing: O(k) where k is the size of the slice

Next, we will explore another fundamental data structure: Linked Lists.
"""

print("
End of Lesson 2.")
