class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        rowLen = len(grid)
        colLen = len(grid[0])
        for r in range(rowLen):
            if grid[r][0] == 0:
                grid[r][0] = 2
            if grid[r][colLen-1] == 0:
                grid[r][colLen-1] = 2
        
        for c in range(colLen):
            if grid[0][c] == 0:
                grid[0][c] = 2
            if grid[rowLen-1][c] == 0:
                grid[rowLen-1][c] = 2
            
        numClosed = 0
        directions = [[0,1],[0,-1],[1,0],[-1,0]]

        def bfs(r,c):
            q = collections.deque()
            q.append((r,c))
            grid[r][c] = 1
            b = True
            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc
                    if 0 <= nr < rowLen and 0 <= nc < colLen and grid[nr][nc] == 0:
                        grid[nr][nc] = 1
                        q.append((nr,nc))
                    if 0 <= nr < rowLen and 0 <= nc < colLen and grid[nr][nc] == 2:
                        b = False
            return b
        for r in range(rowLen):
            for c in range(colLen):
                if grid[r][c] == 0:
                    if bfs(r,c):
                        numClosed += 1
        return numClosed
