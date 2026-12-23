class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #use a bfs iterative approach with a visited set.
        rowLen = len(grid)
        colLen = len(grid[0])
        visited = set()
        largest = 0
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        for r in range(0, rowLen):
            for c in range(0, colLen):
                if grid[r][c] == 1 and (r,c) not in visited:
                    visited.add((r,c))
                    q = collections.deque()
                    q.append((r,c))
                    size = 1
                    while q:
                        row, col = q.popleft()
                        for dr, dc in directions:
                            nr = dr + row
                            nc = dc + col
                            if nr in range(0,rowLen) and nc in range(0,colLen) and (nr,nc) not in visited and grid[nr][nc] == 1:
                                visited.add((nr,nc))
                                size += 1
                                q.append((nr,nc))
                    largest = max(largest, size)
        return largest    

