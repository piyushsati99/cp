# Problem: Static Range Queries (Codeforces Gym 102951D)
# Link: https://codeforces.com/gym/102951/problem/D
# Summary: Apply N range-addition updates [l, r) += v on a length-10^9 zero array, then answer Q range-sum queries [ql, qr).
# Trick: Coordinate-compress all update and query endpoints, apply a 1D difference array to find each segment's value, and build weighted prefix sums using value * (a[i+1] - a[i]) to answer queries in O(1).

from collections import defaultdict

N,Q = map(int,input().split())

dd = defaultdict(int)
coord = set()
coord.add(-1) #extreme left
coord.add(10**9+1) #extreme right

for _ in range(N):
    l,r,v = map(int,input().split())
    coord.add(l)
    coord.add(r)
    dd[l]+=v
    dd[r]-=v

queries = []
for _ in range(Q):
    l,r = map(int,input().split())
    coord.add(l)
    coord.add(r)
    queries.append((l,r))

coord = sorted(coord)
index = {coord[i]: i for i in range(len(coord))}

su = 0
pre = [0]

for i in range(1,len(coord)):
    pre.append(su*(coord[i]-coord[i-1])+pre[-1])
    su+=dd[coord[i]]

for l,r in queries:
    print(pre[index[r]]-pre[index[l]])
