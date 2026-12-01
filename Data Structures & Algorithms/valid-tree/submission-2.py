class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!=n-1: return False
        gp=list(range(n))
        def find(x):
            while gp[x]!=x:
                gp[x]=gp[gp[x]]
                x=gp[x]
            return x

        for a,b in edges:
            ra, rb=find(a), find(b)
            if ra==rb:
                return False
            else:
                gp[ra]=rb
        return True 

        