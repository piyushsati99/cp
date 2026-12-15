# Problem: Diamond Collector (USACO 2016 US Open Silver P2)
# Link: https://usaco.org/index.php?page=viewproblem2&cpid=643
# Summary: Given N diamond sizes and max difference K, choose two disjoint groups of diamonds (each with max - min <= K) to maximize total diamonds displayed.
# Trick: Sort sizes, use two pointers to compute max valid window ending at each index i from left & right, then after calculating prefix & suffix we check pre[pos]+suff[pos+1] to find maximum possible diamonds.

import sys

sys.stdin = open("diamond.in", "r")
sys.stdout = open("diamond.out", "w")
input = sys.stdin.readline

n, diff = map(int,input().split())

a = []

for i in range(n):
    val = int(input())
    a.append(val)

a.sort()

left = [1]*n
right = [1]*n

r = 1
for l in range(n):
    while(r<n and a[r]-a[l]<=diff):
        left[r] = max(r-l+1,left[r-1])
        r+=1
ans = 1
l = n-2
for r in range(n-1,0,-1):
    ans = max(right[r]+left[r-1],ans)
    while(l>-1 and a[r]-a[l]<=diff):
        right[l] = max(r-l+1,right[l+1])
        l-=1

print(ans)



