class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #no need for a visited set cause we can modify the original grid. save memory
        rowLen = len(grid)
        colLen = len(grid[0])
        totalMinutes = 0
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        q = collections.deque()
        for r in range(0,rowLen):
            for c in range(0,colLen):
                if grid[r][c] == 2:
                    q.append((r,c))
        
        while q:
            numRotten = len(q)
            changed = False
            for i in range(numRotten):
                row, col = q.popleft()

                for dr, dc in directions:
                    nr = dr + row
                    nc = dc + col
                    if 0 <= nr < rowLen and 0 <= nc < colLen and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append((nr,nc))
                        changed = True

            if changed:
                totalMinutes += 1
                
        for r in range(0,rowLen):
            for c in range(0,colLen):
                if grid[r][c] == 1:
                    return -1
        return totalMinutes
