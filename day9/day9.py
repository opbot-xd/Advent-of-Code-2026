from collections import defaultdict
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

sys.setrecursionlimit(100000)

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
    
TILES={frozenset('NS'):'|',frozenset('WE'):'-',frozenset('SE'):'F',frozenset('SW'):'7',frozenset('NE'):'L',frozenset('NW'):'J'}
INV={v:k for k,v in TILES.items()}
COST={'|':2,'-':3,'F':5,'7':7,'L':11,'J':13}
DIRS=[('N',-1,0),('S',1,0),('W',0,-1),('E',0,1)]

def solve(s):
    g=[list(r) for r in s.strip().splitlines()]
    R,C=len(g),len(g[0])
    changed=True
    while changed:
        changed=False
        for r in range(R):
            for c in range(C):
                if g[r][c]!='.':continue
                req,forb=set(),set()
                for d,(dr,dc,opp) in DIRS.items():
                    nr,nc=r+dr,c+dc
                    if not(0<=nr<R and 0<=nc<C) or g[nr][nc]=='#':
                        forb.add(d)
                    elif g[nr][nc] in TILES:
                        if opp in TILES[g[nr][nc]]:req.add(d)
                        else:forb.add(d)
                cand=[t for t,cs in TILES.items() if req<=cs and not(cs&forb)]
                if len(cand)==1:
                    g[r][c]=cand[0]
                    changed=True
    print(sum(COST[g[r][c]]*(1+r+1000*c) for r in range(R) for c in range(C) if g[r][c] in COST))


def solve1(s):
    g=[list(r) for r in s.strip().splitlines()]
    R,C=len(g),len(g[0])
    cells=[(r,c) for r in range(R) for c in range(C) if g[r][c]!='#']
    idx={u:i for i,u in enumerate(cells)}
    N=len(cells)
    adj=[[] for _ in range(N)]
    edges=[]
    for i,(r,c) in enumerate(cells):
        for d,dr,dc in DIRS:
            v=(r+dr,c+dc)
            if v in idx and i<idx[v]:
                eid=len(edges)
                edges.append((i,idx[v]))
                adj[i].append((eid,d))
                adj[idx[v]].append((eid,{'N':'S','S':'N','W':'E','E':'W'}[d]))

    st=[-1]*len(edges) #-1:unknown,0:off,1:on
    for i,(r,c) in enumerate(cells):
        if g[r][c] in INV:
            need=INV[g[r][c]]
            for eid,d in adj[i]:
                st[eid]=1 if d in need else 0

    def dfs(st):
        st=st[:]
        chg=True
        while chg:
            chg=False
            for i in range(N):
                ones=sum(st[e]==1 for e,_ in adj[i])
                unk=[e for e,_ in adj[i] if st[e]==-1]
                if ones>2 or ones+len(unk)<2:return None
                if unk and ones==2:
                    for e in unk:st[e]=0
                    chg=True
                elif unk and ones+len(unk)==2:
                    for e in unk:st[e]=1
                    chg=True

        end=list(range(N));sz=[1]*N
        for eid,(u,v) in enumerate(edges):
            if st[eid]==1:
                eu,ev=end[u],end[v]
                if eu==v:
                    if sz[u]!=N:return None
                else:
                    nsz=sz[u]+sz[v]
                    end[eu]=ev;end[ev]=eu;sz[eu]=sz[ev]=nsz

        try:eid=st.index(-1)
        except ValueError:return st
        for val in (1,0):
            st[eid]=val
            res=dfs(st)
            if res:return res
        return None

    ans=dfs(st)
    tot=0
    for i,(r,c) in enumerate(cells):
        t=TILES[frozenset(d for e,d in adj[i] if ans[e]==1)]
        tot+=COST[t]*(1+r+1000*c)
    print(tot)
      
      
      




def main():
    for _ in range(ipt() if MT else 1):
        (solve1(open('input.txt').read()))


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