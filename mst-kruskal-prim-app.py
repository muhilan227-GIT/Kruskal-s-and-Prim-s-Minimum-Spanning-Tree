from flask import Flask, render_template, request, jsonify
import heapq
import time

app = Flask(__name__)


class DisjointSet:
    """Disjoint Set Union (Union-Find) for Kruskal's algorithm."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False

        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a

        self.parent[root_b] = root_a

        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1

        return True


def kruskal_mst(vertices, edges):
    """Find MST using Kruskal's algorithm."""
    sorted_edges = sorted(edges, key=lambda edge: edge["weight"])
    dsu = DisjointSet(vertices)

    mst_edges = []
    total_weight = 0

    for edge in sorted_edges:
        u = edge["u"]
        v = edge["v"]
        weight = edge["weight"]

        if dsu.union(u, v):
            mst_edges.append({
                "u": u,
                "v": v,
                "weight": weight
            })
            total_weight += weight

            if len(mst_edges) == vertices - 1:
                break

    return mst_edges, total_weight


def prim_mst(vertices, edges):
    """Find MST using Prim's algorithm with a min-heap."""
    adjacency = [[] for _ in range(vertices)]

    for edge in edges:
        u = edge["u"]
        v = edge["v"]
        weight = edge["weight"]

        adjacency[u].append((weight, u, v))
        adjacency[v].append((weight, v, u))

    visited = [False] * vertices
    mst_edges = []
    total_weight = 0

    # Start from vertex 0.
    visited[0] = True
    min_heap = []

    for item in adjacency[0]:
        heapq.heappush(min_heap, item)

    while min_heap and len(mst_edges) < vertices - 1:
        weight, u, v = heapq.heappop(min_heap)

        if visited[v]:
            continue

        visited[v] = True

        mst_edges.append({
            "u": u,
            "v": v,
            "weight": weight
        })

        total_weight += weight

        for next_weight, next_u, next_v in adjacency[v]:
            if not visited[next_v]:
                heapq.heappush(
                    min_heap,
                    (next_weight, next_u, next_v)
                )

    return mst_edges, total_weight


def validate_graph(vertices, edges):
    if vertices != 7:
        return "The graph must contain exactly 7 vertices (0–6)."

    if len(edges) != 9:
        return "The graph must contain exactly 9 edges."

    for edge in edges:
        if not (0 <= edge["u"] < vertices and
                0 <= edge["v"] < vertices):
            return "Vertex numbers must be between 0 and 6."

        if edge["u"] == edge["v"]:
            return "Self-loops are not allowed."

        if edge["weight"] < 0:
            return "Edge weights must be non-negative."

    return None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    try:
        data = request.get_json()

        vertices = int(data.get("vertices", 7))
        edges = data.get("edges", [])

        error = validate_graph(vertices, edges)

        if error:
            return jsonify({"error": error}), 400

        # Kruskal timing
        start = time.perf_counter()
        kruskal_edges, kruskal_weight = kruskal_mst(
            vertices, edges
        )
        kruskal_time = (time.perf_counter() - start) * 1000

        # Prim timing
        start = time.perf_counter()
        prim_edges, prim_weight = prim_mst(
            vertices, edges
        )
        prim_time = (time.perf_counter() - start) * 1000

        connected = (
            len(kruskal_edges) == vertices - 1 and
            len(prim_edges) == vertices - 1
        )

        return jsonify({
            "vertices": vertices,
            "edge_count": len(edges),
            "connected": connected,

            "kruskal": {
                "edges": kruskal_edges,
                "total_weight": kruskal_weight,
                "time_ms": round(kruskal_time, 6)
            },

            "prim": {
                "edges": prim_edges,
                "total_weight": prim_weight,
                "time_ms": round(prim_time, 6)
            },

            "same_weight": (
                connected and
                kruskal_weight == prim_weight
            )
        })

    except (TypeError, ValueError, KeyError) as error:
        return jsonify({
            "error": f"Invalid input: {error}"
        }), 400


@app.route("/sample", methods=["GET"])
def sample():
    # Sample connected graph with exactly 7 vertices and 9 edges.
    edges = [
        {"u": 0, "v": 1, "weight": 4},
        {"u": 0, "v": 2, "weight": 3},
        {"u": 1, "v": 2, "weight": 1},
        {"u": 1, "v": 3, "weight": 2},
        {"u": 2, "v": 3, "weight": 4},
        {"u": 3, "v": 4, "weight": 2},
        {"u": 4, "v": 5, "weight": 6},
        {"u": 4, "v": 6, "weight": 3},
        {"u": 5, "v": 6, "weight": 5}
    ]

    return jsonify({
        "vertices": 7,
        "edges": edges
    })


if __name__ == "__main__":
    app.run(debug=True)
