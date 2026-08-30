# Module 4: Advanced Data Structures - Trees and Binary Search Trees (BSTs)

"""
A tree is a hierarchical data structure that consists of nodes connected by edges.
Unlike linear data structures, which have a clear beginning and end, trees have a root,
and each node can have multiple children.

Key Terminology:
- Root: The topmost node in a tree.
- Parent: A node that has child nodes.
- Child: A node that has a parent node.
- Leaf: A node with no children.
- Edge: The link between two nodes.
- Height: The length of the longest path from a node to a leaf.
- Depth: The length of the path from the root to a node.

We will focus on a specific type: the Binary Tree.
A Binary Tree is a tree where each node has at most two children, referred to as the
left child and the right child.
"""

# 1. Implementing a Binary Tree Node
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# 2. Tree Traversal Algorithms (Depth-First Search)
# Traversal is the process of visiting all the nodes of a tree.

def inorder_traversal(node):
    """Visits nodes in Left -> Root -> Right order."""
    if node:
        inorder_traversal(node.left)
        print(node.data, end=' ')
        inorder_traversal(node.right)

def preorder_traversal(node):
    """Visits nodes in Root -> Left -> Right order."""
    if node:
        print(node.data, end=' ')
        preorder_traversal(node.left)
        preorder_traversal(node.right)

def postorder_traversal(node):
    """Visits nodes in Left -> Right -> Root order."""
    if node:
        postorder_traversal(node.left)
        postorder_traversal(node.right)
        print(node.data, end=' ')

# Let's create a simple binary tree manually to test traversals
print("--- Binary Tree Traversal Demonstration ---")
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

print("
Pre-order traversal (Root-Left-Right):")
preorder_traversal(root) # Expected: 1 2 4 5 3

print("

In-order traversal (Left-Root-Right):")
inorder_traversal(root) # Expected: 4 2 5 1 3

print("

Post-order traversal (Left-Right-Root):")
postorder_traversal(root) # Expected: 4 5 2 3 1


# 3. Binary Search Trees (BSTs)
#
# A Binary Search Tree is a special type of binary tree with a specific ordering property:
# - For any given node, all values in its left subtree are less than the node's value.
# - For any given node, all values in its right subtree are greater than the node's value.
# - Both the left and right subtrees must also be binary search trees.
#
# This property makes searching for elements very efficient (O(log n) on average).

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        """Inserts a new node while maintaining the BST property."""
        if self.root is None:
            self.root = TreeNode(data)
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, current_node, data):
        if data < current_node.data:
            # Go to the left subtree
            if current_node.left is None:
                current_node.left = TreeNode(data)
            else:
                self._insert_recursive(current_node.left, data)
        elif data > current_node.data:
            # Go to the right subtree
            if current_node.right is None:
                current_node.right = TreeNode(data)
            else:
                self._insert_recursive(current_node.right, data)
        # If data is equal to current_node.data, we do nothing (no duplicates).

    def search(self, data):
        """Searches for a value in the BST."""
        return self._search_recursive(self.root, data)

    def _search_recursive(self, current_node, data):
        # Base cases: root is null or key is present at root
        if current_node is None or current_node.data == data:
            return current_node

        # Key is greater than root's key
        if data > current_node.data:
            return self._search_recursive(current_node.right, data)

        # Key is smaller than root's key
        return self._search_recursive(current_node.left, data)


print("

--- Binary Search Tree Demonstration ---")
bst = BinarySearchTree()
nodes_to_insert = [50, 30, 70, 20, 40, 60, 80]
print(f"
Inserting the following nodes: {nodes_to_insert}")
for node_data in nodes_to_insert:
    bst.insert(node_data)

# An in-order traversal of a BST will always yield the nodes in sorted order.
print("
In-order traversal of the BST (should be sorted):")
inorder_traversal(bst.root)

print("

Searching for values:")
# Search for a value that exists
found_node = bst.search(40)
print(f"Searching for 40... Found: {'Yes' if found_node else 'No'}")

# Search for a value that does not exist
not_found_node = bst.search(99)
print(f"Searching for 99... Found: {'Yes' if not_found_node else 'No'}")


"""
BST Performance:
- Search, Insert, Delete:
  - Average Case: O(log n) - This is very fast and is the main advantage of BSTs.
  - Worst Case: O(n) - This happens if the tree becomes unbalanced (e.g., looks like a
    linked list, which can occur if you insert elements in sorted order).
    More advanced trees like AVL or Red-Black trees have self-balancing properties
    to prevent this worst-case scenario.

Next, we will cover another essential non-linear data structure: Graphs.
"""

print("

End of Lesson 5.")
