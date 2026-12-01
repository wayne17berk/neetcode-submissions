class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        gp=list(range(len(edges)))
        res=[]        
        def find(x):
            while gp[x]!=x:
                gp[x]=gp[gp[x]]
                x=gp[x]
            return x
        
        for a,b in edges:
            ra, rb=find(a-1), find(b-1)
            if ra==rb:
                res.append([a,b])
            else:
                gp[ra]=rb
        return edges[-1] if len(res)>1 else res[0]