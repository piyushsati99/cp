# Problem: Angry Cows (USACO 2016 January Gold P1)
# Link: https://usaco.org/index.php?page=viewproblem2&cpid=597
# Summary: Given N hay bale positions, find the minimum initial blast power R for a single cow to trigger a decaying chain reaction that detonates all bales.
# Trick: Precompute dpl/dpr via DP + bisect, then binary search on 2R and sweep intervals [i, j] with two pointers checking 2 * max(dpl[i], dpr[j]) <= 2R - 2.

from bisect import bisect_left, bisect_right
import sys

sys.stdin = open("angry.in",'r')
sys.stdout = open("angry.out",'w')

input = sys.stdin.readline

n = int(input())
a = []
for _ in range(n):
    x = int(input())
    a.append(x)
a.sort()

dpl = [0]*n
dpr = [0]*n

for l in range(1,n):
    if a[l]-a[l-1]>dpl[l-1]:
        dpl[l] = a[l]-a[l-1]
    else:
        v1 = dpl[l-1]
        pos = bisect_left(a,a[l]-v1)
        if dpl[pos]<v1:
            dpl[l] = v1
        else:
            dpl[l] = v1+1

for r in range(n-2,-1,-1):
    if a[r+1]-a[r]>dpr[r+1]:
        dpr[r] = a[r+1]-a[r]
    else:
        v1 = dpr[r+1]
        pos = bisect_right(a,a[r]+v1)-1
        if dpr[pos]<v1:
            dpr[r] = v1
        else:
            dpr[r] = v1+1
dpl[0] = -1
dpr[-1] = -1

def possible(twice_r,a,dpl,dpr):
    j = 0
    n = len(a)
    for i in range(n):
        while(j+1<n and a[j+1]-a[i]<=twice_r):
            j+=1
        if 2*max(dpr[j],dpl[i]) <= twice_r -2:
            return True
    return False

lo = -1 #not possible
hi = a[-1]-a[0] #possible

while(lo+1<hi):
    mid = (lo+hi)//2
    if possible(mid,a,dpl,dpr):
        hi = mid
    else:
        lo = mid

print(hi/2)
