class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        course_map = defaultdict(list)
        result = [] * numCourses
        result_set = set()

        for course, prereq in prerequisites:
            course_map[course].append(prereq)
        
        def dfs(course, visited):
            if course_map[course] == []:
                result.append(course)
                result_set.add(course)
                return True
            
            if course in visited:
                return False
            
            visited.add(course)
            for prereq in course_map[course]:
                if prereq in result_set:
                    continue
                
                if not dfs(prereq, visited):
                    return False
            
            result.append(course)
            result_set.add(course)
            return True
                 
        for course in range(numCourses):
            if course in result_set:
                continue

            if course_map[course] == []:
                result.append(course)
                result_set.add(course)
                continue
            
            if not dfs(course, set()):
                return []
            
        return result
            