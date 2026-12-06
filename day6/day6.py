from collections import defaultdict,deque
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

def solve():
    file=open('input.txt')
    x=file.read().split()
    file.close()
    adj={}
    for line in x:
        u,rhs=line.split("-")
        u=int(u);adj.setdefault(u,set())
        for x in rhs.split(","):
            v=int(x);adj.setdefault(v,set())
            adj[u].add(v);adj[v].add(u)
    corners=[k for k, nb in adj.items() if len(nb)==2]
    dist={c:0 for c in corners};q=deque(corners)
    ans,mx=corners[0],0
    #multisource bfs from corners and return max distance
    while q:
        u = q.popleft()
        if dist[u]>mx:mx,ans=dist[u],u
        for v in adj[u]:
            if v not in dist:dist[v]=dist[u]+1;q.append(v)
    print(ans)
from collections import deque

def solve2():
    anchors={1:(47,30),2:(29,59),3:(56,35)}
    target=2026
    file=open('input.txt')
    x=file.read().split()
    file.close()
    adj={}
    for line in x:
        u,rhs=line.split("-")
        u=int(u);adj.setdefault(u,set())
        for tok in rhs.split(","):
            v=int(tok);adj.setdefault(v,set())
            adj[u].add(v);adj[v].add(u)
    corners=[k for k,nb in adj.items() if len(nb)==2]
    start=corners[0]
    n_a,n_b=sorted(adj[start])
    row0=[start,n_a]
    prev,cur=start,n_a
    while len(adj[cur])!=2:
        nxt=[nb for nb in adj[cur] if nb!=prev and len(adj[nb])<=3]
        prev,cur=cur,nxt[0]
        row0.append(cur)
    n=len(row0)
    col0=[start,n_b]
    prev,cur=start,n_b
    while len(adj[cur])!=2:
        nxt=[nb for nb in adj[cur] if nb!=prev and len(adj[nb])<=3]
        prev,cur=cur,nxt[0]
        col0.append(cur)
    grid=[[0]*n for _ in range(n)]
    coords={}
    for c in range(n):
        grid[0][c]=row0[c]
        coords[row0[c]]=(0,c)
    for r in range(1,n):
        grid[r][0]=col0[r]
        coords[col0[r]]=(r,0)
    for r in range(1,n):
        for c in range(1,n):
            up=grid[r-1][c]
            left=grid[r][c-1]
            cand=[v for v in adj[up] if v in adj[left] and v not in coords]
            grid[r][c]=cand[0]
            coords[cand[0]]=(r,c)
    def tf(r,c,s):
        if s==0:return(r,c)
        if s==1:return(c,n-1-r)
        if s==2:return(n-1-r,n-1-c)
        if s==3:return(n-1-c,r)
        if s==4:return(r,n-1-c)
        if s==5:return(c,r)
        if s==6:return(n-1-r,c)
        return(n-1-c,n-1-r)
    aids=list(anchors.keys())
    r0,c0=coords[aids[0]]
    tx0,ty0=anchors[aids[0]]
    for s in range(8):
        sx0,sy0=tf(r0,c0,s)
        dx,dy=tx0-sx0,ty0-sy0
        if all((tf(*coords[a],s)[0]+dx,tf(*coords[a],s)[1]+dy)==anchors[a] for a in aids):
            tr,tc=coords[target]
            fx,fy=tf(tr,tc,s)
            print(f"{fx+dx},{fy+dy}")
            return

def main():
    for _ in range(ipt() if MT else 1):
        print(solve2())  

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