class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pReach = set()
        aReach = set()
        rowLen = len(heights)
        colLen = len(heights[0])
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        pVisited = set()
        aVisited = set()
        pQueue = collections.deque()
        aQueue = collections.deque()
        #iterate through the rows
        for r in range(rowLen):
            # pReach.add([r,0])
            # aReach.add([r, colLen - 1])
            pQueue.append((r,0))
            aQueue.append((r, colLen - 1))
        for c in range(colLen):
            # pReach.add([[0, c]])
            # aReach.add([rowLen - 1, c])
            pQueue.append((0, c))
            aQueue.append((rowLen - 1, c))
        
        while pQueue:
            r, c = pQueue.popleft()
            currHeight = heights[r][c]
            pVisited.add((r,c))
            pReach.add((r,c))
            for dr, dc in directions:
                nr = dr + r
                nc = dc + c
                if 0 <= nr < rowLen and 0 <= nc < colLen and (nr,nc) not in pVisited and heights[nr][nc] >= currHeight:
                    pVisited.add((nr,nc))
                    pQueue.append((nr,nc))
                    #pReach.append([nr,nc])

        while aQueue:
            r, c = aQueue.popleft()
            currHeight = heights[r][c]
            aVisited.add((r,c))
            aReach.add((r,c))

            for dr, dc in directions:
                nr = dr + r
                nc = dc + c
                if 0 <= nr < rowLen and 0 <= nc < colLen and (nr,nc) not in aVisited and heights[nr][nc] >= currHeight:
                    aVisited.add((nr,nc))
                    aQueue.append((nr,nc))
                    #aReach.append([nr,nc])
        
        return [list(x) for x in pReach & aReach]
        


        

        

        