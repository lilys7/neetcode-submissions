class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #define a bfs helper function, iterate through islands and when we hit a 1 call bfs.
        
        #this is acc dfs lol. DFS uses stack and recursion, bfs is iterative
        rowLen = len(grid)
        colLen = len(grid[0])
        visited = set()
        num = 0
        directions = [[0,1], [0,-1], [1,0], [-1,0]]

        for r in range(0,rowLen):
            for c in range(0,colLen):
                if grid[r][c] == '1' and (r,c) not in visited:
                    q = collections.deque()
                    q.append((r,c))
                    num += 1
                    visited.add((r,c))
                    
                    while q:

                        row,col = q.popleft()
                        
                        for dr, dc in directions:
                            nr = row + dr
                            nc = col + dc
                            if nr in range(0,rowLen) and nc in range(0,colLen) and grid[nr][nc] == '1' and (nr,nc) not in visited: 
                                visited.add((nr,nc))
                                q.append((nr,nc))

        return num
                    

        
