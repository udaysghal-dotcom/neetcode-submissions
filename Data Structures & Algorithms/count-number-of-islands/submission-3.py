class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        result = 0

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1" and (i, j) not in seen:
                    self.traverse(grid, i, j, seen)
                    result += 1
        
        return result

    def isValid(self, grid, i, j):
        if 0 <= i < len(grid) and 0 <= j < len(grid[i]):
            return grid[i][j] == "1"
        
        return False

    def traverse(self, grid, i, j, seen):
        seen.add((i,j))

        # right
        if self.isValid(grid, i, j+1) and (i, j+1) not in seen:
            self.traverse(grid, i, j+1, seen)

        # left
        if self.isValid(grid, i, j-1) and (i, j-1) not in seen:
            self.traverse(grid, i, j-1, seen)

        # down
        if self.isValid(grid, i+1, j) and (i+1, j) not in seen:
            self.traverse(grid, i+1, j, seen)

        if self.isValid(grid, i-1, j) and (i-1, j) not in seen:
            self.traverse(grid, i-1, j, seen)
        
        return