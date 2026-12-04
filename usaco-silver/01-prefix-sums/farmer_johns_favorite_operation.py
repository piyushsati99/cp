# Problem: Farmer John's Favorite Operation (USACO 2025 January Silver P2)
# Link: https://usaco.org/index.php?page=viewproblem2&cpid=1471
# Summary: Choose integer x to minimize sum of min distance from each a_i to a multiple of M.
# Trick: Take a_i mod M, sort and duplicate (+M) to unwrap the circle, then slide a length-N window using prefix sums to evaluate distance to each window's median.
t = int(input())

def solve():
    n,m = map(int,input().split())
    a = list(map(int,input().split()))
    a = [a[i]%m for i in range(n)]
    a.sort()
    for i in range(n):
        a.append(a[i]+m)
    pre = [0]*(2*n+1)
    for i in range(2*n):
        pre[i+1] = pre[i]+a[i]

    ans = 10**17
    for j in range(n):
        l = j
        r = l+n-1
        med_idx = l+n//2
        lsum = (a[med_idx]*(med_idx-l))-(pre[med_idx] - pre[l])
        rsum = pre[r+1]-pre[med_idx+1] - (a[med_idx]*(r-med_idx))
        ans = min(ans,lsum+rsum)
    
    return ans

for _ in range(t):
    ans = solve()
    print(ans)
