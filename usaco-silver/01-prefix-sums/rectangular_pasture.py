# Problem: Rectangular Pasture (USACO 2020 Dec Silver P2)
# Link: https://usaco.org/index.php?page=viewproblem2&cpid=1063
# Summary: Count subsets of N points with distinct coordinates that can be enclosed by an axis-aligned rectangle.
# Trick: Coordinate-compress to an N x N 2D prefix sum grid, sort by x, fix boundary points (i <= j), and sum choices using that strip.
n = int(input())
arx = []
ary = []
ar = []
for _ in range(n):
    x,y = map(int,input().split())
    ar.append((x,y))
    arx.append(x)
    ary.append(y)
arx.sort()
ary.sort()
dx = {}
dy = {}
dx[arx[0]] = 0
idx = 0
for i in range(1,n):
    if arx[i-1]==arx[i]:
        continue
    idx+=1
    dx[arx[i]] = idx

dy[ary[0]] = 0
idy = 0
for i in range(1,n):
    if ary[i-1]==ary[i]:
        continue
    idy+=1
    dy[ary[i]] = idy
idx+=1
idy+=1
pre = [[0 for _ in range(idy+1)] for _ in range(idx+1)]

arnew = []
for i in range(n):
    x,y = ar[i]
    arnew.append((dx[x],dy[y]))
    pre[dx[x]+1][dy[y]+1] = 1
arnew.sort()
ans = 0
for r in range(1,idx+1):
    for c in range(1,idy+1):
        pre[r][c] += pre[r-1][c]+pre[r][c-1]-pre[r-1][c-1]

ans=1 #empty set
#note: idy = idx given question... below replace n by idy if duplicates or smth

for i in range(n):
    x,y = arnew[i]
    x+=1
    y+=1
    for j in range(i,n):
        xx,yy = arnew[j]
        xx+=1
        yy+=1
        yh = max(yy,y)
        yl = min(yy,y)
        left = pre[xx][yl] - pre[x-1][yl]
        right = pre[xx][n] - pre[x-1][n]-pre[xx][yh-1] + pre[x-1][yh-1]
        ans +=left*right

#print(pre)
print(ans)
