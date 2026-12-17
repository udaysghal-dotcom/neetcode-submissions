class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        result = 0

        adj_map = [[] for _ in range(n)]
        for u, v in edges:
            adj_map[u].append(v)
            adj_map[v].append(u)
        
        def dfs(node, parent):
            if node in visited:
                return

            visited.add(node)
            for n in adj_map[node]:
                if n == parent:
                    continue
                
                dfs(n, node)
            
            return
        
        
        for i in range(n):
            if i in visited:
                continue 
            
            dfs(i, -1)
            result += 1

            if len(visited) == n:
                break
        
        return result
        