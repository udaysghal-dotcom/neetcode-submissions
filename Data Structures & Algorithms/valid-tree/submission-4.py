class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        tree_map = [[] for _ in range(n)]
        is_valid = set()
        is_connected = False

        for coming, going in edges:
            tree_map[coming].append(going)
            tree_map[going].append(coming)

        def dfs(node, visited, parent):
            nonlocal n, is_connected
            if node in visited:
                return False
            
            visited.add(node)
            for no in tree_map[node]:
                if no == parent:
                    continue
                
                if not dfs(no, visited, node):
                    return False
            
            is_valid.add(node)
            if len(visited) == n:
                is_connected = True

            return True

        # for index, _ in enumerate(tree_map):
        #     if index in is_valid:
        #         continue
            
        #     if not dfs(index, set(), -1):
        #         return False
        
        return dfs(0, set(), -1) and is_connected