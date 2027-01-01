class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        numServers = 0
        rows = defaultdict(int)
        cols = defaultdict(int)
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    rows[r] += 1
                    cols[c] += 1
        print(rows)
        print(cols)
        total = 0

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    if rows[r] >1 or cols[c] > 1:
                        total += 1
        
        return total


