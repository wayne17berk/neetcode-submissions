class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q=deque()
        time, fresh=0,0
        directions=[[1,0],[-1,0],[0,-1],[0,1]]
        rows, cols=len(grid), len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    fresh+=1
                elif grid[r][c]==2:
                    q.append((r,c))     
        while fresh>0 and q:
            for i in range(len(q)):
                r,c=q.popleft()
                for dr, dc in directions:
                    nextrow, nextcol=r+dr, c+dc
                    if min(nextrow, nextcol)>=0 and nextrow<rows and nextcol<cols and grid[nextrow][nextcol]==1:
                        grid[nextrow][nextcol]=2
                        fresh-=1
                        q.append((nextrow,nextcol))
            time+=1
        return time if fresh==0 else -1