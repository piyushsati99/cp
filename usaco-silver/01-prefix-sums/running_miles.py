# Problem: Running Miles (Codeforces 1826D)
# Link: https://codeforces.com/contest/1826/problem/D
# Summary: Choose three distinct indices l < m < r in array b to maximize b[l] + b[m] + b[r] - (r - l).
# Trick: Fix middle index m; split objective into independent (b[l] + l) + b[m] + (b[r] - r) prefix/suffix maxes.

t = int(input())

def solve():
    n = int(input())
    ar = list(map(int,input().split()))
    pre = [0]*(n+1)
    pre[0] = 0
    suf = [0]*(n+1)
    suf[-1] = -10**6
    for i in range(n):
        pre[i+1] = max(pre[i],ar[i]+i)
        suf[n-1-i] = max(suf[n-1-i+1],ar[n-1-i]-(n-1-i))
    ans = -10**6
    for i in range(1,n-1):
        ans = max(ans,ar[i]+pre[i]+suf[i+1])
    return ans

for _ in range(t):
    a = solve()
    print(a)
