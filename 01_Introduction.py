# Module 1: Introduction to Data Structures

"""
Welcome to your first lesson on Data Structures and Algorithms in Python!

This lesson covers the fundamentals:
1. What are Data Structures?
2. Why are they important?
3. Big O Notation: Understanding Algorithm Complexity
"""

# 1. What are Data Structures?
#
# A data structure is a specialized format for organizing, processing, retrieving, and storing data.
# Think of them as containers designed to hold data in a way that makes it efficient
# to work with. The choice of data structure depends on the problem you are solving.

# 2. Why are they important?
#
# Data structures are fundamental to computer science because they are the building blocks
# of efficient algorithms. Choosing the right data structure can have a huge impact on
# the performance of your program. For example, finding an item in a list of a million
# elements can be incredibly fast or very slow, depending on how you've structured the data.

# 3. Big O Notation: Understanding Algorithm Complexity
#
# Big O notation is a mathematical notation that describes the limiting behavior of a
# function when the argument tends towards a particular value or infinity. In computer
# science, we use it to classify algorithms according to how their run time or space
# requirements grow as the input size grows.
#
# In simple terms, Big O tells us how the performance of an algorithm scales.
#
# Let's look at some common Big O complexities with Python examples.

# O(1) - Constant Time
# The runtime is constant. It does not change regardless of the size of the input data.
def constant_time_example(my_list):
    """
    This function takes the same amount of time to execute, no matter how long the list is.
    Accessing an element in a Python list by its index is an O(1) operation.
    """
    return my_list[0]

# Example:
my_list_1 = [1, 2, 3]
my_list_2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Accessing the first element takes the same time for both lists.
print(f"O(1) example on short list: {constant_time_example(my_list_1)}")
print(f"O(1) example on long list: {constant_time_example(my_list_2)}")


# O(n) - Linear Time
# The runtime grows linearly with the size of the input (n). If the input size doubles,
# the runtime also roughly doubles.
def linear_time_example(my_list):
    """
    This function iterates through the entire list once.
    The time it takes is directly proportional to the number of elements in the list.
    """
    for item in my_list:
        print(item)

# Example:
print("
O(n) example on short list:")
linear_time_example(my_list_1)
print("
O(n) example on long list:")
linear_time_example(my_list_2) # This will take longer than the first call.


# O(n^2) - Quadratic Time
# The runtime is proportional to the square of the input size. This is common in algorithms
# that involve nested iterations over the data. These are often inefficient for large datasets.
def quadratic_time_example(my_list):
    """
    This function has a nested loop. For each element, it iterates through the list again.
    If the list has 'n' items, the inner loop runs 'n' times for each of the 'n' outer loop
    iterations, resulting in n*n = n^2 operations.
    """
    for item_1 in my_list:
        for item_2 in my_list:
            print(f"({item_1}, {item_2})")

# Example:
print("
O(n^2) example on a small list:")
quadratic_time_example([1, 2]) # 2*2 = 4 pairs will be printed.


# O(log n) - Logarithmic Time
# The runtime grows logarithmically with the input size. These algorithms are very efficient
# because the time it takes to run them increases slowly as the input size grows.
# A classic example is Binary Search, which we will cover in a later lesson.
# In a binary search, we repeatedly divide the search interval in half.

def logarithmic_time_example(n):
    """
    This function demonstrates logarithmic behavior. In each iteration, 'i' is doubled.
    It will take log2(n) iterations to reach 'n'.
    """
    i = 1
    while i < n:
        print(i)
        i *= 2

print("
O(log n) example with n=16:")
logarithmic_time_example(16) # Will print 1, 2, 4, 8

"""
Summary of Common Big O Complexities (from best to worst):
- O(1)      - Constant: Excellent
- O(log n)  - Logarithmic: Very Good
- O(n)      - Linear: Good
- O(n log n) - Linearithmic: Okay (e.g., efficient sorting algorithms)
- O(n^2)    - Quadratic: Can be slow
- O(2^n)    - Exponential: Very slow
- O(n!)     - Factorial: Extremely slow, avoid if possible

Next, we will move on to our first real data structure: Arrays and Lists.
"""

print("
End of Lesson 1.")
