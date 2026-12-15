# Problem: Sum of Three Values (CSES 1641)
# Link: https://cses.fi/problemset/task/1641
# Topic: Sorting & Searching — Two Pointers
# Trick: Sort (value, original_index) pairs, fix element i, and scan i+1..n-1 with left/right two pointers in O(N^2) with early sum pruning.

n,x = map(int,input().split())

a = list(map(int,input().split()))
a = [(a[i],i+1) for i in range(n)]
a.sort()
ans = (0,0,0)
flag = 0

for i in range(n-2):
    if a[i][0]>x:
        break
    if flag:
        break
    r = n-1
    val = a[i][0]+a[r][0]
    for l in range(i+1,n-1):
        val += a[l][0]
        while(val>x and r>l+1):
            val-=a[r][0]
            r-=1
            val+=a[r][0]
        if val==x:
            flag=1
            ans = (a[i][1],a[l][1],a[r][1])
            break
        val-=a[l][0]


if ans == (0,0,0):
    print("IMPOSSIBLE")
else:
    ans = list(ans)
    ans.sort()
    print(ans[0],ans[1],ans[2])
