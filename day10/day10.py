from collections import defaultdict,deque
import heapq
from functools import lru_cache
from bisect import bisect_right,bisect_left,bisect
import random
from itertools import accumulate
import sys
import math as m
import os
from io import BytesIO, IOBase
input = sys.stdin.readline
if(os.path.exists('input.txt')):
    sys.stdin = open("input.txt","r")


MOD       = 10**9 + 7
INF       = float('inf')
NINF      = float('-inf')
MT        = 0

import math as m
import sys
rand=random.randint(1,1000000)
def val(x):
    return int(3**(x+1)+x*3**(x-1))
from collections import Counter


def gcd(x, y):
    """greatest common divisor of x and y"""
    while y:
        x, y = y, x % y
    return x


def memodict(f):
    """memoization decorator for a function taking a single argument"""
    class memodict(dict):
        def __missing__(self, key):
            ret = self[key] = f(key)
            return ret

    return memodict().__getitem__


def pollard_rho(n):
    """returns a random factor of n"""
    if n & 1 == 0:
        return 2
    if n % 3 == 0:
        return 3

    s = ((n - 1) & (1 - n)).bit_length() - 1
    d = n >> s
    for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
        p = pow(a, d, n)
        if p == 1 or p == n - 1 or a % n == 0:
            continue
        for _ in range(s):
            prev = p
            p = (p * p) % n
            if p == 1:
                return gcd(prev - 1, n)
            if p == n - 1:
                break
        else:
            for i in range(2, n):
                x, y = i, (i * i + i) % n
                f = gcd(abs(x - y), n)
                while f == 1:
                    x, y = (x * x + i) % n, (y * y + i) % n
                    y = (y * y + i) % n
                    f = gcd(abs(x - y), n)
                if f != n:
                    return f
    return n


@memodict
def prime_factors(n):
    """returns a Counter of the prime factorization of n"""
    if n <= 1:
        return Counter()
    f = pollard_rho(n)
    return Counter([n]) if f == n else prime_factors(f) + prime_factors(n // f)


def distinct_factors(n):
    """returns a list of all distinct factors of n"""
    factors = [1]
    for p, exp in prime_factors(n).items():
        factors += [p**i * factor for factor in factors for i in range(1, exp + 1)]
    return factors


def all_factors(n):
    """returns a sorted list of all distinct factors of n"""
    small, large = [], []
    for i in range(1, int(n**0.5) + 1, 2 if n & 1 else 1):
        if not n % i:
            small.append(i)
            large.append(n // i)
    if small[-1] == large[-1]:
        large.pop()
    large.reverse()
    small.extend(large)
    return small

def bfs(g,st):
    n=len(g)
    m=len(g[0])
    d=[[-1]*m for _ in range(n)]
    q=[st]
    d[st[0]][st[1]]=0
    for x,y in q:
        for dx,dy in ((-1,0),(1,0),(0,-1),(0,1)):
            nx,ny=x+dx,y+dy
            if 0<=nx<n and 0<=ny<m and g[nx][ny]!='#' and d[nx][ny]==-1:
                d[nx][ny]=d[x][y]+1
                q.append((nx,ny))
    return d


def hungarian(a):
    n=len(a)
    m=len(a[0])
    if n>m:
        return -1

    u=[0]*(n+1)
    v=[0]*(m+1)
    p=[0]*(m+1)
    way=[0]*(m+1)
    INF=10**15

    for i in range(1,n+1):
        p[0]=i
        j0=0
        mn=[INF]*(m+1)
        vis=[False]*(m+1)

        while True:
            vis[j0]=True
            i0=p[j0]
            delta=INF
            j1=0

            for j in range(1,m+1):
                if not vis[j]:
                    cur=a[i0-1][j-1]-u[i0]-v[j]
                    if cur<mn[j]:
                        mn[j]=cur
                        way[j]=j0
                    if mn[j]<delta:
                        delta=mn[j]
                        j1=j

            if delta==INF:
                return -1

            for j in range(m+1):
                if vis[j]:
                    u[p[j]]+=delta
                    v[j]-=delta
                else:
                    mn[j]-=delta

            j0=j1
            if p[j0]==0:
                break

        while True:
            j1=way[j0]
            p[j0]=p[j1]
            j0=j1
            if j0==0:
                break

    ans=0
    for j in range(1,m+1):
        if p[j]:
            if a[p[j]-1][j-1]>=10**9:
                return -1
            ans+=a[p[j]-1][j-1]

    return ans


def solve():
    regions=[]
    g=[]
    for s in sys.stdin:
        s=s.strip()
        if not s:
            if g:
                regions.append(g)
                g=[]
        else:
            g.append(s)
    if g:
        regions.append(g)

    ans=1

    for g in regions:
        n=len(g)
        m=len(g[0])

        robots=[]
        shelters=[]

        for i in range(n):
            for j in range(m):
                if g[i][j]=='@':
                    robots.append((i,j))
                elif g[i][j]=='S':
                    shelters.append((i,j))

        R=len(robots)
        S=len(shelters)

        if R>S:
            print(-1)
            return

        cost=[[10**9]*S for _ in range(R)]

        for i,st in enumerate(robots):
            d=bfs(g,st)
            for j,(x,y) in enumerate(shelters):
                if d[x][y]!=-1:
                    cost[i][j]=d[x][y]

        cur=hungarian(cost)

        if cur==-1:
            print(-1)
            return

        ans*=cur

    print(ans)
    
      
def solve2():
    data=sys.stdin.read().splitlines()
    grids=[]
    g=[]
    for s in data:
        if s.strip():
            g.append(s.strip())
        elif g:
            grids.append(g)
            g=[]
    if g:
        grids.append(g)

    ans=1

    for g in grids:
        n=len(g)
        m=len(g[0])
        robots=[]
        shelters=[]

        for i in range(n):
            for j in range(m):
                if g[i][j]=='@':
                    robots.append(i*m+j)
                elif g[i][j]=='S':
                    shelters.append(i*m+j)

        k=len(robots)
        if k>len(shelters):
            print(-1)
            return

        cells=n*m
        dirs=[(-1,0),(1,0),(0,-1),(0,1)]
        nxt=[[-1]*cells for _ in range(4)]

        for i in range(n):
            for j in range(m):
                u=i*m+j
                if g[i][j]=='#':
                    continue
                for d,(dx,dy) in enumerate(dirs):
                    x,y=i+dx,j+dy
                    if 0<=x<n and 0<=y<m and g[x][y]!='#':
                        nxt[d][u]=x*m+y

        ds=[[INF]*len(shelters) for _ in range(cells)]

        for j,st in enumerate(shelters):
            ds[st][j]=0
            q=deque([st])
            while q:
                u=q.popleft()
                x,y=divmod(u,m)
                for dx,dy in dirs:
                    nx,ny=x+dx,y+dy
                    if 0<=nx<n and 0<=ny<m:
                        v=nx*m+ny
                        if g[nx][ny]!='#' and ds[v][j]==INF:
                            ds[v][j]=ds[u][j]+1
                            q.append(v)

        @lru_cache(None)
        def heuristic(state):
            a=[[ds[p][j] for j in range(len(shelters))] for p in state]
            vals=sorted(set(x for row in a for x in row if x<INF))

            def possible(mx):
                match=[-1]*len(shelters)

                def dfs(i,vis):
                    for j in range(len(shelters)):
                        if a[i][j]<=mx and not vis[j]:
                            vis[j]=1
                            if match[j]==-1 or dfs(match[j],vis):
                                match[j]=i
                                return True
                    return False

                order=sorted(range(k),key=lambda i:sum(x<=mx for x in a[i]))
                for i in order:
                    if not dfs(i,[False]*len(shelters)):
                        return False
                return True

            lo,hi=0,len(vals)-1
            res=INF
            while lo<=hi:
                mid=(lo+hi)//2
                if possible(vals[mid]):
                    res=vals[mid]
                    hi=mid-1
                else:
                    lo=mid+1
            return res

        def move(state,d):
            occ=set(state)
            if d==0:
                order=sorted(state,key=lambda p:p//m)
            elif d==1:
                order=sorted(state,key=lambda p:-(p//m))
            elif d==2:
                order=sorted(state,key=lambda p:p%m)
            else:
                order=sorted(state,key=lambda p:-(p%m))

            for u in order:
                occ.remove(u)
                v=nxt[d][u]
                if v!=-1 and v not in occ:
                    occ.add(v)
                else:
                    occ.add(u)

            return tuple(sorted(occ))

        start=tuple(sorted(robots))
        target=set(shelters)

        pq=[(heuristic(start),0,start)]
        dist={start:0}
        res=-1

        while pq:
            f,neg_g,state=heapq.heappop(pq)
            cd=-neg_g

            if dist.get(state)!=cd:
                continue

            if all(p in target for p in state):
                res=cd
                break

            for d in range(4):
                ns=move(state,d)
                if ns==state:
                    continue

                ng=cd+1
                if ng<dist.get(ns,INF):
                    h=heuristic(ns)
                    if h==INF:
                        continue
                    dist[ns]=ng
                    heapq.heappush(pq,(ng+h,-ng,ns))

        if res==-1:
            print(-1)
            return

        print("Region:",res)
        ans*=res

    print(ans)
      




def main():
    for _ in range(ipt() if MT else 1):
        (solve2())  

# region fastio



BUFSIZE = 8192


class FastIO(IOBase):
    newlines = 0

    def __init__(self, file):
        self._file = file
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None

    def read(self):
        while True:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines = 0
        return self.buffer.read()

    def readline(self):
        while self.newlines == 0:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()

    def flush(self):
        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)


class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")


sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")

# endregion

if __name__ == "__main__":
    finp        = sys.stdin.readline
    njoin       = lambda x: '\n'.join(map(str, x))
    ljoin       = lambda x: ' '.join(map(str, x))
    sjoin       = lambda x: '\n'.join(x)
    ilist       = lambda: list(map(int, finp().split()))
    slist       = lambda: list(input())
    slists      = lambda: input().split()
    ivars       = lambda: map(int, finp().split())
    ipt         = lambda: int(finp())
    yes         = lambda: print("YES")
    no          = lambda: print("NO") 
    main()