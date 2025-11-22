class Solution:
    def dsf(self, grid, r, c):
        grid[r][c] = '0'
        arr = [(r-1, c),(r+1, c), (r, c-1), (r, c+1)]
        for row, col in arr:
            if row >= 0 and col >= 0 and row <len(grid) and col < len(grid[row]) and grid[row][col] == '1':
                self.dsf(grid, row, col)
    def numIslands(self, grid: List[List[str]]) -> int:
        numIsland = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == '1':
                    self.dsf(grid, i, j)
                    numIsland += 1
        return numIsland
        