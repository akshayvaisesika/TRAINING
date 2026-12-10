'''ADJACENCY LIST'''

# graph = {
#     'A': ['B', 'C'],
#     'B': ['A', 'D'],
#     'C': ['A'],
#     'D': ['B']
# }

# print(graph['A'])

'''ADJACENCY MATRIX'''

# matrix = [
#     [0, 1, 1],
#     [1, 0, 0],
#     [1, 0, 0]
# ]
# print(matrix)


'''BREATH FIRST SEARCH'''

# from collections import deque

# def bfs(graph,start):
#     visited=set()
#     queue=deque([start])
#     visited.add(start)

#     while queue:
#         current=queue.popleft()
#         print(current)

#         for neighbours in graph[current]:
#             if neighbours not in visited:
#                 visited.add(neighbours)
#                 queue.append(neighbours)
    
# graph = {
#     'A': ['B', 'C'],
#     'B': ['A', 'D', 'E'],
#     'C': ['A', 'F'],
#     'D': ['B'],
#     'E': ['B'],
#     'F': ['C']
# }

# bfs(graph, 'A')


'''DEPTH FIRST SEARCH - USING RECURSION'''

# def dfs(graph, start, visited=None):
#     if visited is None:
#         visited = set()

#     visited.add(start)
#     print(start)

#     for neighbour in graph[start]:
#         if neighbour not in visited:
#             dfs(graph, neighbour, visited)

# graph = {
#     'A': ['B', 'C'],
#     'B': ['A', 'D', 'E'],
#     'C': ['A', 'F'],
#     'D': ['B'],
#     'E': ['B'],
#     'F': ['C']
# }

# dfs(graph, 'A')



'''DEPTH FIRST SEARCH - USING STACK'''

# def dfs(graph,start):
#     visited=set()
#     stack=[start]

#     while stack:
#         current=stack.pop()

#         if current not in visited:
#             visited.add(current)
#             print(current)

#             for neighbours in reversed(graph[current]):
#                 if neighbours not in visited:
#                     stack.append(neighbours)

# graph = {
#     'A': ['B', 'C'],
#     'B': ['A', 'D', 'E'],
#     'C': ['A', 'F'],
#     'D': ['B'],
#     'E': ['B'],
#     'F': ['C']
# }

# dfs(graph, 'A')


'''DIJKSTRA'S ALGORITHM'''

# import heapq

# graph = {
#     'A': [('B', 4), ('C', 2)],
#     'B': [('A', 4), ('C', 1)],
#     'C': [('A', 2), ('B', 1)]
# }

# def dijkstra(graph, start):
#     distances = {node: float('inf') for node in graph}
#     distances[start] = 0

#     priority_queue = [(0, start)]

#     while priority_queue:
#         current_distance, current_node = heapq.heappop(priority_queue)

#         if current_distance > distances[current_node]:
#             continue

#         for neighbour, weight in graph[current_node]:
#             new_distance = current_distance + weight

#             if new_distance < distances[neighbour]:
#                 distances[neighbour] = new_distance
#                 heapq.heappush(priority_queue, (new_distance, neighbour))

#     return distances

# print(dijkstra(graph, 'A'))



'''KRUSKAL'S ALGORITHM'''

# class DSU:
#     def __init__(self, vertices):
#         self.parent = {v: v for v in vertices} #Initially, every vertex is its own parent.
#         self.rank = {v: 0 for v in vertices}

#     def find(self, node):
#         if self.parent[node] != node:
#             self.parent[node] = self.find(self.parent[node])
#         return self.parent[node]

#     def union(self, a, b):
#         root_a = self.find(a)
#         root_b = self.find(b)

#         if root_a == root_b:
#             return False

#         if self.rank[root_a] < self.rank[root_b]:
#             self.parent[root_a] = root_b
#         elif self.rank[root_a] > self.rank[root_b]:
#             self.parent[root_b] = root_a
#         else:
#             self.parent[root_b] = root_a
#             self.rank[root_a] += 1

#         return True

    
# def kruskal(vertices, edges):

#     dsu = DSU(vertices)

#     edges.sort(key=lambda edge: edge[2])

#     mst = []
#     total_weight = 0

#     for u, v, weight in edges:
#         if dsu.union(u, v):
#             mst.append((u, v, weight))
#             total_weight += weight

#         if len(mst) == len(vertices) - 1:
#             break

#     return mst, total_weight



# vertices = ['A', 'B', 'C', 'D']

# edges = [
#     ('A', 'B', 2),
#     ('A', 'C', 5),
#     ('B', 'C', 1),
#     ('B', 'D', 4),
#     ('C', 'D', 3)
# ]

# mst, total = kruskal(vertices, edges)

# print("MST:", mst)
# print("Total weight:", total)




'''PRIM'S ALGORITHM'''
import heapq

def prim(graph, start):
    visited = set()
    min_heap = [(0, start, None)]

    mst = []
    total_weight = 0

    while min_heap:
        weight, node, parent = heapq.heappop(min_heap)

        if node in visited:
            continue

        visited.add(node)

        if parent is not None:
            mst.append((parent, node, weight))
            total_weight += weight

        for neighbour, edge_weight in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    min_heap,
                    (edge_weight, neighbour, node)
                )

    return mst, total_weight

graph = {
    'A': [('B', 2), ('C', 3)],
    'B': [('A', 2), ('D', 4)],
    'C': [('A', 3), ('D', 1)],
    'D': [('B', 4), ('C', 1)]
}