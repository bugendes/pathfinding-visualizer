import heapq, random
class Grid:
    def __init__(s,w=30,h=12): s.w,s.h=w,h; random.seed(42); s.g=[[1 if random.random()<0.25 else 0 for _ in range(w)] for _ in range(h)]
    def ok(s,x,y): return 0<=x<s.w and 0<=y<s.h and s.g[y][x]==0
    def nb(s,x,y):
        for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            if s.ok(x+dx,y+dy): yield(x+dx,y+dy)
    def show(s,p=None,v=None):
        p,v=set(p or []),set(v or [])
        for y in range(s.h):
            r=""
            for x in range(s.w):
                if (x,y) in p: r+="*"
                elif (x,y) in v: r+="."
                elif s.g[y][x]: r+="#"
                else: r+=" "
            print(f"  |{r}|")
def astar(g,start,goal):
    f,cf,c=[(0,start)],{start:None},{start:0}; v=[]
    while f:
        _,cur=heapq.heappop(f)
        if cur==goal: break
        v.append(cur)
        for n in g.nb(*cur):
            nc=c[cur]+1
            if n not in c or nc<c[n]: c[n]=nc; heapq.heappush(f,(nc+abs(n[0]-goal[0])+abs(n[1]-goal[1]),n)); cf[n]=cur
    p,n=[],goal
    while n and n in cf: p.append(n); n=cf[n]
    return p[::-1],v
def main():
    g=Grid(); s,gl=(0,0),(29,11); g.g[s[1]][s[0]]=0; g.g[gl[1]][gl[0]]=0
    print("PATHFINDING")
    p,v=astar(g,s,gl)
    print(f"A*: visited={len(v)}, path={len(p)}")
    g.show(p,v)
if __name__=="__main__": main()
