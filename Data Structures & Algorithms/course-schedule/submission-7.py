class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        course_map = defaultdict(list)

        for course, prereq in prerequisites:            
            course_map[course].append(prereq)
        
        def dfs(course, visited):
            if course in visited:
                return False
            
            visited.add(course)
            for c in course_map[course]:
                if not dfs(c, visited):
                    return False

            visited.remove(course)
            course_map[course] = []
            return True

        for course in range(numCourses):
            if course_map[course] == []:
                continue
            
            visited = set()
            result = dfs(course, visited)        
            
            if not result:
                return False
                        
        return True
