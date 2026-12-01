class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj=[[] for _ in range(numCourses)]
        indeg=[0]*numCourses
        order=[]
        for a, b in prerequisites: 
            adj[b].append(a)
            indeg[a]+=1
        q=deque(i for i in range(numCourses) if indeg[i]==0)
        while q:
            curr=q.popleft()
            order.append(curr)
            if len(order)==numCourses:
                return order
            for nxt in adj[curr]:
                indeg[nxt]-=1
                if indeg[nxt]==0:
                    q.append(nxt)
                    
        return []