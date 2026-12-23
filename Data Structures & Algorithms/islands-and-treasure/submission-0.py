class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
       # bfs approach
       #should we not have a visited set cause we want to revisit?
       #maybe just visited for visited treasure
       #we should do multisource bfs and the first time we reach a cell is the shortest distance it will be
        rowLen = len(grid)
        colLen = len(grid[0])
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        q = collections.deque()
        for r in range(0, rowLen):
            for c in range(0,colLen):
                if grid[r][c] == 0:
                    q.append((r,c))
        while q:
            row, col = q.popleft()
            for dr, dc in directions:
                nr = dr + row
                nc = dc + col
                if 0 <= nr < rowLen and 0 <= nc < colLen and grid[nr][nc] == 2147483647:
                    #visited.add((nr,nc))
                    #we set the value at nr nc to be the closest value >= 0 + 1
                    grid[nr][nc] = min(grid[nr][nc], grid[row][col] + 1)
                    q.append((nr,nc))

                


