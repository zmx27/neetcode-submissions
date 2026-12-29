class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # cycle detection using reverse topological sort 
        # build graph with directed edges src->dest
        # indegree(x) tracks how many courses have x as pre-req
        indegree = [0] * numCourses 
        adj = [[] for i in range(numCourses)]
        for course, prereq in prerequisites:
            indegree[prereq] += 1
            adj[course].append(prereq)
            # adj list matches idx to list of its prereqs it needs 
        
        q = deque()
        for n in range(len(indegree)):
            if indegree[n] == 0:
                q.append(n)
        
        finish = 0
        while q:
            node = q.popleft()
            finish += 1
            for nei in adj[node]:
                indegree[nei] -= 1
                # one less course has nei as a prereq
                if indegree[nei] == 0:
                    q.append(nei)

        return finish == numCourses