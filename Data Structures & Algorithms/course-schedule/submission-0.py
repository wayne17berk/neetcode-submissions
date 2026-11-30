class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indeg=[0]*numCourses
        adj=[[] for _ in range(numCourses)]
        done=0
        for a,b in prerequisites:
            adj[b].append(a)
            indeg[a]+=1

        q=deque(i for i in range(numCourses) if indeg[i]==0)

        while q:
            curr=q.popleft()
            done+=1
            for nxt in adj[curr]:
                indeg[nxt]-=1
                if indeg[nxt] ==0:
                    q.append(nxt)

        return done==numCourses