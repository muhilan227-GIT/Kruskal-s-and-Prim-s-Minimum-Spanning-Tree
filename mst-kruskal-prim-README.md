# Implementation of Kruskal's and Prim's Algorithms for Minimum Spanning Tree

## Problem Statement

Given a weighted undirected graph with 7 vertices (0–6) and 9 edges, find the Minimum Spanning Tree (MST) using both:

1. Kruskal's Algorithm
2. Prim's Algorithm

Verify that both algorithms produce the same total minimum weight and analyze their time complexity.

This project provides a Flask-based web application where users can enter a graph and calculate the MST using both algorithms.

---

## Features

- Supports exactly 7 vertices: `0` to `6`.
- Supports exactly 9 weighted undirected edges.
- Implements Kruskal's Algorithm.
- Implements Prim's Algorithm using a min-heap.
- Uses Disjoint Set Union (Union-Find) for Kruskal's algorithm.
- Displays the MST edges selected by each algorithm.
- Displays the total MST weight.
- Verifies whether both algorithms produce the same minimum weight.
- Displays execution time for both algorithms.
- Provides time complexity analysis.
- Includes a sample graph.

---

## Project Structure

```text
mst-kruskal-prim/
│
├── app.py
├── README.md
│
└── templates/
    └── index.html
```

---

## Technologies Used

- Python 3
- Flask
- HTML5
- CSS3
- JavaScript
- Heap / Priority Queue
- Disjoint Set Union (Union-Find)

---

# Installation

Install Flask:

```bash
pip install flask
```

---

# Run the Application

Run the Python application:

```bash
python app.py
```

Then open your browser:

```text
http://127.0.0.1:5000
```

---

# Graph Requirements

The application requires:

```text
Vertices = 7
Vertex numbers = 0, 1, 2, 3, 4, 5, 6
Edges = 9
```

Each edge contains:

```text
(u, v, weight)
```

The graph is undirected, so:

```text
(u, v, w) == (v, u, w)
```

---

# Sample Graph

The application provides this default graph:

| Edge | U | V | Weight |
|---|---:|---:|---:|
| E1 | 0 | 1 | 4 |
| E2 | 0 | 2 | 3 |
| E3 | 1 | 2 | 1 |
| E4 | 1 | 3 | 2 |
| E5 | 2 | 3 | 4 |
| E6 | 3 | 4 | 2 |
| E7 | 4 | 5 | 6 |
| E8 | 4 | 6 | 3 |
| E9 | 5 | 6 | 5 |

For this sample graph, one MST is:

```text
(1, 2) -> 1
(1, 3) -> 2
(3, 4) -> 2
(0, 2) -> 3
(4, 6) -> 3
(5, 6) -> 5
```

Total minimum weight:

```text
1 + 2 + 2 + 3 + 3 + 5 = 16
```

Therefore:

```text
Kruskal MST Weight = 16
Prim MST Weight    = 16
```

Both algorithms produce the same minimum total weight.

Note that if multiple edges have the same weight, Kruskal and Prim may produce different MST edge sets while still having the same total minimum weight.

---

# Kruskal's Algorithm

Kruskal's algorithm is an edge-based greedy algorithm.

## Steps

1. Sort all edges by increasing weight.
2. Initialize a Disjoint Set Union (DSU).
3. Select the smallest edge.
4. Check whether adding the edge creates a cycle.
5. If it does not create a cycle, add it to the MST.
6. Continue until `V - 1` edges are selected.

For 7 vertices, an MST contains:

```text
V - 1 = 7 - 1 = 6 edges
```

## Example

Sorted edges:

```text
(1,2,1)
(1,3,2)
(3,4,2)
(0,2,3)
(4,6,3)
(0,1,4)
(2,3,4)
(5,6,5)
(4,5,6)
```

Kruskal selects:

```text
(1,2,1)
(1,3,2)
(3,4,2)
(0,2,3)
(4,6,3)
(5,6,5)
```

Total:

```text
16
```

---

# Prim's Algorithm

Prim's algorithm is a vertex-based greedy algorithm.

This implementation uses:

- Adjacency list
- Min-heap / priority queue
- Visited array

## Steps

1. Start from vertex `0`.
2. Mark the starting vertex as visited.
3. Add all edges connected to the current vertex to a min-heap.
4. Select the minimum-weight edge that connects to an unvisited vertex.
5. Add the selected edge to the MST.
6. Mark the new vertex as visited.
7. Add its outgoing edges to the min-heap.
8. Continue until all vertices are included.

For the sample graph, Prim can produce an MST with total weight:

```text
16
```

---

# Verification

The application compares:

```text
Kruskal Total Weight
```

with:

```text
Prim Total Weight
```

If they are equal, the application displays:

```text
Verified: Both algorithms produced the same MST total weight.
```

This verifies the correctness of the MST result.

Important:

If all edge weights are distinct, the MST is unique.

If duplicate edge weights exist, two algorithms may select different edges but still produce MSTs with the same minimum total weight.

---

# Time Complexity Analysis

Let:

```text
V = number of vertices
E = number of edges
```

For this problem:

```text
V = 7
E = 9
```

## Kruskal's Algorithm

Kruskal first sorts all edges:

```text
O(E log E)
```

The Union-Find operations with path compression and union by rank are nearly constant amortized time.

Therefore:

```text
Time Complexity = O(E log E)
```

For the given graph:

```text
O(9 log 9)
```

Space complexity:

```text
O(V + E)
```

---

## Prim's Algorithm

This implementation uses an adjacency list and a binary min-heap.

The complexity is:

```text
O((V + E) log V)
```

For the given graph:

```text
O((7 + 9) log 7)
```

Space complexity:

```text
O(V + E)
```

---

# Complexity Comparison

| Algorithm | Main Data Structure | Time Complexity | Space Complexity |
|---|---|---|---|
| Kruskal | Union-Find | O(E log E) | O(V + E) |
| Prim | Min-Heap + Adjacency List | O((V + E) log V) | O(V + E) |

---

# Kruskal vs Prim

| Feature | Kruskal | Prim |
|---|---|---|
| Approach | Edge-based | Vertex-based |
| Starts with | Sorted edges | Starting vertex |
| Main data structure | Union-Find | Min-Heap |
| Best suited for | Sparse graphs | Dense graphs |
| Cycle detection | Union-Find | Visited array |
| Time Complexity | O(E log E) | O((V + E) log V) |

---

# Conclusion

Both Kruskal's and Prim's algorithms are greedy algorithms used to find a Minimum Spanning Tree of a connected weighted undirected graph.

For the sample graph with 7 vertices and 9 edges:

```text
Kruskal MST Total Weight = 16
Prim MST Total Weight    = 16
```

Therefore, both algorithms successfully find the same minimum total MST weight.

Kruskal's algorithm is particularly convenient when working directly with a list of edges, while Prim's algorithm is often effective when the graph is represented using adjacency lists and a priority queue.
