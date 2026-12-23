class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        import heapq

        adj = defaultdict(list)
        for u, v, time in times:
            adj[u].append((v, time))

        min_heap = [(0, k)]
        visited = set()

        def bfs():
            while min_heap:
                time, node = heapq.heappop(min_heap)
                if node in visited:
                    continue
                    
                visited.add(node)
                if len(visited) == n:
                    return time

                for next_node, next_time in adj[node]:
                    if next_node in visited:
                        continue
                    
                    heapq.heappush(min_heap, (time+next_time, next_node))
            
            return -1

        return bfs()
