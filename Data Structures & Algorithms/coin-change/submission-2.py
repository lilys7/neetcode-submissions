class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = [None] * (amount + 1)
        minNum = amount
        def numCoin(x):
            minNum = float('inf')
            if x == 0:
                return 0
            #cuts out excess recursion
            if memo[x] is not None:
                return memo[x]
            
            for c in coins:
                if x - c >= 0:
                    res = numCoin(x-c)
                    if res != -1:
                        minNum = min(minNum, 1+ res)
            if minNum == float('inf'):
                memo[x] = -1
            else:
                memo[x] = minNum

            
            return memo[x]
        return numCoin(amount)