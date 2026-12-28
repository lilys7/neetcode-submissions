class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        graph = defaultdict(list)
        num = 0
        for p, c in edges:
            graph[p].append(c)
            graph[c].append(p)
        
        def dfs(node, parent):
            # if node in path:
            #     return False
            if node in visited:
                return True
            visited.add(node)
            # path.add(node)
            for c in graph[node]:
                if c == parent:
                    continue
                dfs(c, node)
                # if not dfs(c, node):
                #     return False
            
            return True
        
        for i in range(n):
            if i not in visited:
                num += 1
                dfs(i, None)
        return num



