# Problem: Array Division (CSES 1085)
# Link: https://cses.fi/problemset/task/1085
# Summary: Split an array of N positive integers into K contiguous subarrays to minimize the maximum subarray sum.
# Trick: Binary search on the max subarray sum in [max(a), sum(a)], greedily packing elements into each subarray until adding the next exceeds mid and checking if <= K subarrays are used.

n,k = map(int,input().split())
a = list(map(int,input().split()))

def possible(val,k,a):
    n,s,i,count = len(a), 0, 0, 0
    while(count<k and i<n):
        if s+a[i]>val:
            count+=1
            s = 0
        else:
            s+=a[i]
            i+=1
    return i==n

lo = max(a)-1 #not possible
hi = sum(a) #possible
while(lo+1<hi):
    mid = (lo+hi)//2
    if possible(mid,k,a):
        hi = mid
    else:
        lo = mid

print(hi)
