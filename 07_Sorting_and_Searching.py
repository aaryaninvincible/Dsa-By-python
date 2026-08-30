# Module 5: Sorting and Searching Algorithms

"""
Sorting and searching are among the most common operations performed on data structures.
Understanding how they work and their efficiency is crucial for writing good code.
"""

# 1. Searching Algorithms
#
# Searching algorithms are used to find a specific element within a collection.

# a) Linear Search
#
# This is the simplest search algorithm. It sequentially checks each element of the
# list until a match is found or the whole list has been searched.
#
# - Time Complexity: O(n) - as it may need to scan the entire list.
# - Works on both sorted and unsorted lists.

def linear_search(data_list, target):
    """Returns the index of the target if found, else returns -1."""
    for i in range(len(data_list)):
        if data_list[i] == target:
            return i
    return -1

# b) Binary Search
#
# Binary search is a highly efficient algorithm but has one critical requirement:
# THE LIST MUST BE SORTED.
#
# It works by repeatedly dividing the search interval in half. If the value of the
# search key is less than the item in the middle of the interval, narrow the interval
# to the lower half. Otherwise, narrow it to the upper half.
#
# - Time Complexity: O(log n) - Incredibly fast for large datasets.

def binary_search(sorted_list, target):
    """Returns the index of the target if found, else returns -1."""
    low = 0
    high = len(sorted_list) - 1

    while low <= high:
        mid = (low + high) // 2  # Find the middle index

        if sorted_list[mid] == target:
            return mid
        elif sorted_list[mid] < target:
            # The target is in the right half
            low = mid + 1
        else:
            # The target is in the left half
            high = mid - 1
    return -1 # Target not found


print("--- Searching Demonstration ---")
my_list = [3, 41, 52, 26, 38, 57, 9, 49]
print(f"Unsorted list: {my_list}")
print(f"Linear Search for 26: Index {linear_search(my_list, 26)}")

sorted_list = sorted(my_list)
print(f"
Sorted list: {sorted_list}")
print(f"Binary Search for 26: Index {binary_search(sorted_list, 26)}")
print(f"Binary Search for 100: Index {binary_search(sorted_list, 100)}")


# 2. Sorting Algorithms
#
# Sorting algorithms arrange elements in a specific order (e.g., ascending).

# a) Bubble Sort
#
# A simple but inefficient sorting algorithm that repeatedly steps through the list,
# compares adjacent elements and swaps them if they are in the wrong order.
#
# - Time Complexity: O(n^2) - Not suitable for large datasets.

def bubble_sort(data_list):
    n = len(data_list)
    for i in range(n):
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            if data_list[j] > data_list[j + 1]:
                # Swap
                data_list[j], data_list[j + 1] = data_list[j + 1], data_list[j]
    return data_list

# b) Merge Sort
#
# A highly efficient, stable, "divide and conquer" algorithm.
# 1. Divide: Break the list into two halves recursively until they are single elements.
# 2. Conquer: Sort and merge the sublists back together.
#
# - Time Complexity: O(n log n) - Very reliable and efficient.

def merge_sort(data_list):
    if len(data_list) > 1:
        mid = len(data_list) // 2
        left_half = data_list[:mid]
        right_half = data_list[mid:]

        # Recursively sort both halves
        merge_sort(left_half)
        merge_sort(right_half)

        # Merge the sorted halves
        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                data_list[k] = left_half[i]
                i += 1
            else:
                data_list[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            data_list[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            data_list[k] = right_half[j]
            j += 1
            k += 1
    return data_list



print("
--- Sorting Demonstration ---")
unsorted = [64, 34, 25, 12, 22, 11, 90]
print(f"Original unsorted list: {unsorted}")
# Note: We pass copies to keep the original list for each algorithm
print(f"Bubble Sort result: {bubble_sort(unsorted.copy())}")
print(f"Merge Sort result:  {merge_sort(unsorted.copy())}")


"""
A Note on Python's Built-in Sort:

In practice, you will almost always use Python's highly optimized built-in sorting
methods, which are much faster than anything you would write from scratch for
general-purpose use.

- `list.sort()`: Sorts the list in-place.
- `sorted(list)`: Returns a new sorted list, leaving the original unchanged.

These methods use an algorithm called Timsort, which is a hybrid algorithm derived
from merge sort and insertion sort, designed to perform well on many kinds of real-world data.
It has a time complexity of O(n log n).

Example:
my_list = [64, 34, 25, 12, 22, 11, 90]
my_list.sort() # my_list is now [11, 12, 22, 25, 34, 64, 90]
"""

"""
This concludes your introduction to Data Structures and Algorithms in Python!

We have covered:
- Big O Notation
- Arrays/Lists
- Linked Lists
- Stacks and Queues
- Trees and Binary Search Trees
- Graphs and Traversal (BFS, DFS)
- Searching and Sorting Algorithms

The next step is to practice! Try solving problems on platforms like LeetCode or HackerRank
to solidify your understanding. Good luck!
"""

print("
End of Lesson 7.")
