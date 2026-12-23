class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #define a bfs helper function, iterate through islands and when we hit a 1 call bfs.
        

        rowLen = len(grid)
        colLen = len(grid[0])
        visited = set()
        num = 0
        def bfs(r,c):
            #bfs uses a queue and a visited set
            #FIFO
            visited.add((r,c))
            row,col = q.pop()
            directions = [[0,1], [0,-1], [1,0], [-1,0]]
            for dr, dc in directions:
                nr = row + dr
                nc = col + dc
                if nr in range(0,rowLen) and nc in range(0,colLen) and grid[nr][nc] == '1' and (nr,nc) not in visited: 
                    visited.add((nr,nc))
                    q.append((nr,nc))
                    bfs(nr,nc)

        for r in range(0,rowLen):
            for c in range(0,colLen):
                if grid[r][c] == '1' and (r,c) not in visited:
                    q = collections.deque()
                    q.append((r,c))
                    bfs(r,c)
                    num += 1
        return num
                    

        
