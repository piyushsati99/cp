# Problem: Nuske vs Phantom Thnook (AtCoder AGC 015 C)
# Link: https://atcoder.jp/contests/agc015/tasks/agc015_c
# Summary: Count connected components of blue cells inside Q subrectangles of a forest grid.
# Trick: In a forest, #components = #vertices - #edges; subtract 1D prefix sums of dangling edges on the top row and left column (flatten to 1D lists in PyPy3 to avoid MLE).

#  AC code

import sys
input = sys.stdin.readline

n, m, q = map(int, input().split())
grid = [input().strip() for _ in range(n)]

W = m + 1
size = (n + 1) * W

pre_b = [0] * size
pre_e = [0] * size
top_e = [0] * size
left_e = [0] * size

for i in range(1, n + 1):
    row_str = grid[i - 1]
    prev_row_str = grid[i - 2] if i > 1 else None
    r = i * W
    pr = (i - 1) * W
    for j in range(1, m + 1):
        idx = r + j
        if row_str[j - 1] == '1':
            b = 1
            up = 1 if (prev_row_str and prev_row_str[j - 1] == '1') else 0
            lt = 1 if (j > 1 and row_str[j - 2] == '1') else 0
        else:
            b = up = lt = 0

        pre_b[idx] = pre_b[pr + j] + pre_b[idx - 1] - pre_b[pr + j - 1] + b
        pre_e[idx] = pre_e[pr + j] + pre_e[idx - 1] - pre_e[pr + j - 1] + (up + lt)
        top_e[idx] = top_e[idx - 1] + up
        left_e[idx] = left_e[pr + j] + lt

del grid  # free raw strings before reading queries

out = []
for _ in range(q):
    x, y, xx, yy = map(int, input().split())
    r2, r1 = xx * W, (x - 1) * W
    B = pre_b[r2 + yy] - pre_b[r2 + y - 1] - pre_b[r1 + yy] + pre_b[r1 + y - 1]
    E = pre_e[r2 + yy] - pre_e[r2 + y - 1] - pre_e[r1 + yy] + pre_e[r1 + y - 1]

    E -= (top_e[x * W + yy] - top_e[x * W + y - 1])
    E -= (left_e[r2 + y] - left_e[r1 + y])

    out.append(str(B - E))

print('\n'.join(out))


# --- Original 2D Version (Hits MLE on 2000x2000 in PyPy3, kept for completeness) ---
"""

n,m,q = map(int,input().split())
blues = [[0 for _ in range(m+1)] for _ in range(n+1)]
for i in range(n):
    s = input()
    for j in range(m):
        if s[j]=='1':
            blues[i+1][j+1] = 1

preblues = [[0 for _ in range(m+1)] for _ in range(n+1)]
preedges = [[0 for _ in range(m+1)] for _ in range(n+1)]
topedges = [[0 for _ in range(m+1)] for _ in range(n+1)]
leftedges = [[0 for _ in range(m+1)] for _ in range(n+1)]

for i in range(n):
    for j in range(m):
        #number of blues
        preblues[i+1][j+1] = preblues[i][j+1]+preblues[i+1][j]-preblues[i][j]+blues[i+1][j+1]
        #number of edges
        preedges[i+1][j+1] = preedges[i][j+1]+preedges[i+1][j]-preedges[i][j]
        topedges[i+1][j+1] = topedges[i+1][j] + (blues[i][j+1] and blues[i+1][j+1])
        leftedges[i+1][j+1] = leftedges[i][j+1] + (blues[i+1][j] and blues[i+1][j+1])
        if blues[i+1][j+1]:
            preedges[i+1][j+1]+=(blues[i+1][j] + blues[i][j+1])
            
        

for queries in range(q):
    x,y,xx,yy = map(int,input().split())
    B = preblues[xx][yy] - preblues[xx][y-1] - preblues[x-1][yy] + preblues[x-1][y-1]
    E = preedges[xx][yy] - preedges[xx][y-1] - preedges[x-1][yy] + preedges[x-1][y-1]
    #remove dangling edges
    E -= (topedges[x][yy] - topedges[x][y-1])
    E -= (leftedges[xx][y] - leftedges[x-1][y])
    ans = B - E 
    print(ans)
"""
