class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #basically we want to detect cycles. In order to detect cycles i believe we use dfs? idk if bfs also detects cycles
        courses = defaultdict(list)
        #still need a visited set so we avoid repetition
        visited = set()
        for course, pre in prerequisites:
            courses[course].append(pre)

        def dfs(course, path):
            if course not in courses:
                return True
            for c in courses[course]:
                if c in path:
                    return False
                if c not in visited:

                    path.add(c)
                    b = dfs(c, path)
                    if not b:
                        return False
                    path.remove(c)
                    visited.add(c)
            return True

        for i in range(numCourses):
            #cause they are independent
            #visited set is useless fr cause we are iterating throguh all courses in ascneding order
            path = set()
            path.add(i)
            b = dfs(i, path)
            if not b:
                return False
        
        return True
        
        