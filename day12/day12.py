import heapq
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
    with open('input.txt') as f:
        lines=[line.rstrip("\n") for line in f if line.strip()]
    rooms={}
    i=0
    while i<len(lines):
        if lines[i].startswith("Room "):
            name=lines[i].split('"')[1]
            K=len(lines[i+1])
            rec_grid=lines[i+1:i+1+K]
            mun_grid=lines[i+1+K:i+1+2*K]
            rooms[name]=(rec_grid,mun_grid)
            i+=1+2*K
        else:
            i+=1

    D={}
    door_pos={}

    for name,(_,grid) in rooms.items():
        K=len(grid)
        ports={
            0:(0,grid[0].index(".")),
            1:(K-1,grid[K-1].index(".")),
            2:(next(r for r in range(K) if grid[r][0]=="."),0),
            3:(next(r for r in range(K) if grid[r][K-1]=="."),K-1),
        }
        door_pos[name]=(ports[0][1],ports[1][1],ports[2][0],ports[3][0])

        dist_mat=[[INF]*4 for _ in range(4)]
        for p_start,(sr,sc) in ports.items():
            q=deque([(sr,sc,0)])
            seen={(sr,sc)}
            while q:
                r,c,d=q.popleft()
                for p_end,pos in ports.items():
                    if (r,c)==pos:
                        dist_mat[p_start][p_end]=d
                for dr,dc in ((-1,0),(1,0),(0,-1),(0,1)):
                    nr,nc=r+dr,c+dc
                    if 0<=nr<K and 0<=nc<K and grid[nr][nc]=="." and (nr,nc) not in seen:
                        seen.add((nr,nc))
                        q.append((nr,nc,d+1))
        D[name]=dist_mat

    for _ in range(9):
        next_D={}
        for name,(rec_grid,_) in rooms.items():
            K=len(rec_grid)
            cN,cS,rW,rE=door_pos[name]
            outer=[
                (0,cN,0),
                (K-1,cS,1),
                (rW,0,2),
                (rE,K-1,3),
            ]

            dist_mat=[[INF]*4 for _ in range(4)]
            for p_start,(sr,sc,sp) in enumerate(outer):
                dist=[[[INF]*4 for _ in range(K)] for _ in range(K)]
                dist[sr][sc][sp]=0
                pq=[(0,sr,sc,sp)]

                while pq:
                    d,r,c,p=heapq.heappop(pq)
                    if d>dist[r][c][p]:
                        continue

                    sub_mat=D[rec_grid[r][c]][p]
                    for np in range(4):
                        nd=d+sub_mat[np]
                        if nd<dist[r][c][np]:
                            dist[r][c][np]=nd
                            heapq.heappush(pq,(nd,r,c,np))

                    if p==0 and r>0:
                        nr,nc,np=r-1,c,1
                    elif p==1 and r+1<K:
                        nr,nc,np=r+1,c,0
                    elif p==2 and c>0:
                        nr,nc,np=r,c-1,3
                    elif p==3 and c+1<K:
                        nr,nc,np=r,c+1,2
                    else:
                        continue

                    if d+1<dist[nr][nc][np]:
                        dist[nr][nc][np]=d+1
                        heapq.heappush(pq,(d+1,nr,nc,np))

                for p_end,(er,ec,ep) in enumerate(outer):
                    dist_mat[p_start][p_end]=dist[er][ec][ep]

            next_D[name]=dist_mat
        D=next_D

    return D["T"][2][3]



def main():
    for _ in range(ipt() if MT else 1):
        print(solve())  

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