class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        gp=list(range(n))
        def find(x):
            while gp[x]!=x:
                gp[x]=gp[gp[x]]
                x=gp[x]
            return x

        for a,b in edges:
            ra, rb=find(a), find(b)
            if ra==rb:
                continue
            else:
                gp[ra]=rb
                n-=1
        return n

