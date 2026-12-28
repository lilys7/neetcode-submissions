class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        visited = set()
        order = []
        # all the courses and their prereqs to an adjacency list
        courses = defaultdict(list)
        for course, pre in prerequisites:
            courses[course].append(pre)
        #return an array?
        def dfs(c, path):
            if c in visited:
                return True
            if c in path:
                return False
            path.append(c)
            
            
            #this should account for courses with no prereqs i believe?
            for pre in courses[c]:
                if not dfs(pre, path):
                    return False
                
            path.remove(c)
            visited.add(c)
            order.append(c)
            return True
        
        for course in range(numCourses):
            path = []
            if not dfs(course, path):
                return []
            
            
        return order



