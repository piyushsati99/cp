# Problem: Greg and Array (Codeforces 295A)
# Link: https://codeforces.com/contest/295/problem/A
# Summary: Apply K range queries over M range-addition operations on an N-element array.
# Trick: Resolve updates from outer layer to inner layer using two 1D difference arrays (first count operation frequencies, then apply scaled deltas to the array).
n,m,k = map(int,input().split())
a = [0]
a += list(map(int,input().split()))

ops = []
op_cnt = [0]*(m+2)
for i in range(m):
    l,r,d = map(int,input().split())
    ops.append((l,r,d))

for i in range(k):
    x,y = map(int,input().split())
    op_cnt[x]+=1
    op_cnt[y+1]-=1

for i in range(1,m+1):
    op_cnt[i] += op_cnt[i-1]

dd = [0]*(n+2)
for i in range(1,m+1):
    l,r,d = ops[i-1]
    totd = d*op_cnt[i]
    dd[l]+=totd
    dd[r+1]-=totd

ans = []
curr = 0
for j in range(1,n+1):
    curr+=dd[j]
    ans.append(curr+a[j])

print(*ans)
