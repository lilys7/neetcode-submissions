class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rowLen = len(board)
        colLen = len(board[0])
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        q = collections.deque()
        for r in range(rowLen):
            if board[r][0] == 'O':
                q.append((r,0))
                board[r][0] = 'T'
            if board[r][colLen-1] == 'O':
                q.append((r,colLen-1))
                board[r][colLen-1] = 'T'
        for c in range(colLen):
            if board[0][c] == 'O':
                q.append((0,c))
                board[0][c] = 'T'
            if board[rowLen-1][c] == 'O':
                q.append((rowLen-1, c))
                board[rowLen-1][c] = 'T'
        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rowLen and 0 <= nc < colLen and board[nr][nc] == 'O':
                    q.append((nr,nc))
                    board[nr][nc] = 'T'
        for r in range(rowLen):
            for c in range(colLen):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'T':
                    board[r][c] = 'O'

