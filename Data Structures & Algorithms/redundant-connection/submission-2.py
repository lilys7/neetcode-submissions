class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        #do the dfs logic first
        hashmap = defaultdict(list)
        for p, c in edges:
            hashmap[p].append(c)
            hashmap[c].append(p)
        
        visited = set()
        cycleNodes = set()
        def dfs(node, path, prev):
            
            #we detect a cycle and return False or should we add the node to the cycled set
            if node in cycleNodes:
                return
            if node in path:
                print("here")
                #only update where the repeated node first appears
                idx = path.index(node)
                cycleNodes.update(path[idx:])
                #this excludes the previous nodes in the path as they aren't actually part of the cycle.
                print(cycleNodes)
                return
            if node in visited:
                return
            path.append(node)
            for c in hashmap[node]:
                if c == prev:
                    continue
                dfs(c, path, node)
            visited.add(node)
            path.remove(node)
            return
        
        path = []
        #edges.reverse()
        #Just iterate backwards, no need to reverse it
        dfs(1, path, None)
        for edge in reversed(edges):
            if edge[0] in cycleNodes and edge[1] in cycleNodes:
                return edge
        return []

        
