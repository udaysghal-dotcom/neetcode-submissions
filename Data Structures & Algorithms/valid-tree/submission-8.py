class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        tree_map = [[] for _ in range(n)]
        for coming, going in edges:
            tree_map[coming].append(going)
            tree_map[going].append(coming)

        visited = set()
        def dfs(node, parent):
            if node in visited:
                return False
            
            visited.add(node)
            for no in tree_map[node]:
                if no == parent:
                    continue
                
                if not dfs(no, node):
                    return False
            
            return True

        return dfs(0, -1) and len(visited) == n