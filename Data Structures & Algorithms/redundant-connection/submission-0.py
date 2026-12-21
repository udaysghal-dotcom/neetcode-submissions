class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]: 
        n = len(edges)
        adj_matrix = [[] for _ in range(n+1)]

        for node1, node2 in edges:
            adj_matrix[node1].append(node2)
            adj_matrix[node2].append(node1)

        visited = set()
        cycle = set()
        cycle_start = -1
        
        def dfs(node, parent):
            nonlocal cycle_start
            if node in visited:
                cycle_start = node
                return True

            visited.add(node)
            for n in adj_matrix[node]:
                if n == parent:
                    continue 
                if dfs(n, node):
                    if cycle_start != -1:
                        cycle.add(node)
                    if node == cycle_start:
                        cycle_start = -1
                    
                    return True

            return False 
        
        dfs(1, -1)
        for node1, node2 in reversed(edges):
            if node1 in cycle and node2 in cycle:
                return [node1, node2]

        return []