# Module 4: Advanced Data Structures - Graphs

"""
A graph is a non-linear data structure consisting of a set of vertices (or nodes)
and a set of edges that connect these vertices. Graphs are used to model relationships
and networks.

Key Terminology:
- Vertex: A node in the graph.
- Edge: A connection between two vertices.
- Undirected Graph: Edges have no direction (e.g., a Facebook friendship).
- Directed Graph: Edges have a direction (e.g., following someone on Twitter).
- Weighted Graph: Edges have a "cost" or "weight" associated with them.
"""

# 1. Graph Representations
#
# There are two common ways to represent a graph:
#
# a) Adjacency Matrix: A 2D array where `matrix[i][j]` indicates an edge.
#    - Pros: Fast to check if an edge exists between two specific vertices.
#    - Cons: Uses a lot of space (V^2), even for graphs with few edges (sparse graphs).
#
# b) Adjacency List: A dictionary where keys are vertices and values are lists of
#    their neighbors.
#    - Pros: Space-efficient for sparse graphs. Easy to get all neighbors of a vertex.
#    - Cons: Slower to check for a specific edge compared to the matrix.
#
# We will use an Adjacency List, as it's the most common representation for most problems.

from collections import defaultdict, deque

class Graph:
    def __init__(self):
        # We use a defaultdict to easily handle vertices that are added implicitly.
        self.adjacency_list = defaultdict(list)

    def add_edge(self, u, v):
        """Adds an edge to an undirected graph."""
        # For an undirected graph, the edge goes both ways.
        self.adjacency_list[u].append(v)
        self.adjacency_list[v].append(u)

    def display(self):
        """Prints the adjacency list representation of the graph."""
        for vertex, neighbors in self.adjacency_list.items():
            print(f"Vertex {vertex}: -> {neighbors}")


# 2. Graph Traversal Algorithms
#
# Traversal means visiting every vertex in the graph. We must keep track of visited
# nodes to avoid infinite loops if the graph contains cycles.

# a) Breadth-First Search (BFS)
#
# BFS explores the graph layer by layer. It starts at a source vertex, explores all
# its neighbors, and then for each of those neighbors, explores their unexplored
# neighbors, and so on.
#
# - Uses a QUEUE (FIFO).
# - Useful for finding the shortest path in an unweighted graph.

def bfs(graph, start_node):
    """Performs Breadth-First Search on a graph."""
    visited = set()      # A set to keep track of visited nodes.
    queue = deque([start_node]) # A queue for BFS, starting with the source node.
    result = []          # The order of visited nodes.

    visited.add(start_node)

    while queue:
        # Dequeue a vertex from the front of the queue
        vertex = queue.popleft()
        result.append(vertex)

        # Get all adjacent vertices of the dequeued vertex.
        # If a neighbor has not been visited, mark it as visited and enqueue it.
        for neighbor in graph.adjacency_list[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result

# b) Depth-First Search (DFS)
#
# DFS explores as far as possible along each branch before backtracking. It starts at a
# source vertex, explores one of its neighbors, then that neighbor's neighbor, and so on,
# until it hits a dead end. Then it backtracks and explores other branches.
#
# - Can be implemented using a STACK (iteratively) or RECURSION (implicitly using the call stack).
# - Useful for finding cycles, pathfinding, or topological sorting.

def dfs_recursive(graph, start_node, visited=None, result=None):
    """Performs Depth-First Search on a graph using recursion."""
    if visited is None:
        visited = set()
    if result is None:
        result = []

    # Mark the current node as visited and add it to the result list.
    visited.add(start_node)
    result.append(start_node)

    # Recur for all the vertices adjacent to this vertex.
    for neighbor in graph.adjacency_list[start_node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, result)
    return result


print("--- Graph Traversal Demonstration ---")
# Let's build a graph.
#
#       A --- B
#       |     |
#       |     C
#       |     |
#       D --- E

g = Graph()
g.add_edge('A', 'B')
g.add_edge('A', 'D')
g.add_edge('B', 'C')
g.add_edge('C', 'E')
g.add_edge('D', 'E')

print("Graph Adjacency List:")
g.display()

print("
Breadth-First Search (BFS) starting from 'A':")
bfs_result = bfs(g, 'A')
print(bfs_result) # A possible valid result: ['A', 'B', 'D', 'C', 'E']

print("
Depth-First Search (DFS) starting from 'A':")
dfs_result = dfs_recursive(g, 'A')
print(dfs_result) # A possible valid result: ['A', 'B', 'C', 'E', 'D']


"""
When to use BFS vs. DFS?

- Use BFS if:
  - You need to find the shortest path in an unweighted graph.
  - You are exploring a graph layer by layer.

- Use DFS if:
  - You need to check for cycles in a graph.
  - You want to explore a path to its end (e.g., solving a maze).
  - You are performing a topological sort.

This concludes our introduction to core data structures! The final module will
cover essential sorting and searching algorithms that operate on these structures.
"""

print("
End of Lesson 6.")
