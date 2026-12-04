# Problem: Forest Queries (CSES 1652)
# Link: https://cses.fi/problemset/task/1652
# Summary: Given an n x n grid of trees and q subrectangle queries, count trees inside each subrectangle.
# Trick: Precompute 1-indexed 2D prefix sums and answer queries in O(1) via inclusion-exclusion: pref[y2][x2] - pref[y1-1][x2] - pref[y2][x1-1] + pref[y1-1][x1-1].
n,q = map(int,input().split())

pre = [[0 for _ in range(n+1)] for _ in range(n+1)]
for i in range(n):
    s = input() #note: * is tree, . is empty
    for j in range(n):
        pre[i+1][j+1] = pre[i+1][j] + int(s[j]=='*')
    for j in range(n):
        pre[i+1][j+1]+=pre[i][j+1]

for queries in range(q):
    r1,c1,r2,c2 = map(int,input().split())
    ans = pre[r2][c2] + pre[r1-1][c1-1] - pre[r1-1][c2] - pre[r2][c1-1]
    print(ans)
