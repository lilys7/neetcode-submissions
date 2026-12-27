class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #use a bfs iterative approach with a visited set.
        # rowLen = len(grid)
        # colLen = len(grid[0])
        # visited = set()
        # largest = 0
        # directions = [[0,1], [0,-1], [1,0], [-1,0]]
        # for r in range(0, rowLen):
        #     for c in range(0, colLen):
        #         if grid[r][c] == 1 and (r,c) not in visited:
        #             visited.add((r,c))
        #             q = collections.deque()
        #             q.append((r,c))
        #             size = 1
        #             while q:
        #                 row, col = q.popleft()
        #                 for dr, dc in directions:
        #                     nr = dr + row
        #                     nc = dc + col
        #                     if nr in range(0,rowLen) and nc in range(0,colLen) and (nr,nc) not in visited and grid[nr][nc] == 1:
        #                         visited.add((nr,nc))
        #                         size += 1
        #                         q.append((nr,nc))
        #             largest = max(largest, size)
        # return largest    
        rowLen = len(grid)
        colLen = len(grid[0])
        directions = [[0,1],[0,-1], [-1,0], [1,0]]
        #since we are doing dfs we dont need a extra stack, use the call stack. we also need the maxArea variable to keep track of a max area
        maxArea = 0
        
        def dfs(r,c):
            if r < 0 or r >= rowLen or c < 0 or c >= colLen:
                return 0
            if grid[r][c] == 0:
                return 0
            area = 1
            grid[r][c] = 0
            for dr,dc in directions:
                nr = r + dr
                nc = c + dc   
                area += dfs(nr, nc)
            return area

        for r in range(rowLen):
            for c in range(colLen):
                if grid[r][c] == 1:
                    size = dfs(r,c)
                    maxArea = max(maxArea, size)
        return maxArea

