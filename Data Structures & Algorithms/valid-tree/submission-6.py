class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set()
        tree = defaultdict(list)
        for parent, child in edges:
            tree[parent].append(child)
            tree[child].append(parent)
        
        def dfs(node, path, parent):
            if node in path:
                return False
            if node in visited:
                return True
            path.add(node)
            for c in tree[node]:
                if c == parent:
                    continue
                if not dfs(c, path, node):
                    return False
            
            visited.add(node)
            #path.remove(node)
            return True

        #we dont add the parent node to the visited set until after it has fully been traversed ?
        path = set()
        if not dfs(0, path, None):
            return False
        if len(visited) != n:
                return False
        #path.remove(i)
        return True
