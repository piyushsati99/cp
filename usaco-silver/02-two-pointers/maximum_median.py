from bisect import bisect_right

n,k = map(int,input().split())
a = list(map(int,input().split()))
a.sort()

#given: n is odd

pre = [0]*(n+1)
for i in range(n):
    pre[i+1] = pre[i]+a[i]

lo = a[n//2]
hi = 10**11

while(lo+1<hi):
    mid = (lo+hi)//2
    pos = bisect_right(a,mid)
    if pos<n//2:
        lo = mid
        continue
    if mid*(pos-n//2) - (pre[pos]-pre[n//2]) <=k:
        lo = mid
    else:
        hi = mid


print(lo)
