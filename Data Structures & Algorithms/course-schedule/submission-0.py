class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #visited set w already looked at courses, hashmap mapping each course with its prereqs. if in visited set alr we ret false cause a loop is detected
        visited = set()
        hashmap = defaultdict(list)
        for course, pre in prerequisites:
            hashmap[course].append(pre)

        def dfs(c):
            if c in visited:
                return False
            if hashmap[c] == []:
                return True
            visited.add(c)
            for p in hashmap[c]:
                if not dfs(p):
                    return False
            visited.remove(c)
            #set equal to empty list so if we ever look at again just return true immediately
            hashmap[c] = []
            return True
        for course in range(numCourses):
            if not dfs(course):
                return False
        return True
            


            
