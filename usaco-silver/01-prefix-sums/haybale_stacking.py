# Problem: Haybale Stacking (USACO 2012 Jan Bronze P2 / SPOJ HAYBALE)
# Link: https://usaco.org/index.php?page=viewproblem2&cpid=104
# Summary: Apply K range-increment instructions [A, B] to N initially empty stacks and find the median stack height.
# Trick: Use a 1D difference array of size N + 2 (diff[a] += 1, diff[b + 1] -= 1), take prefix sums, sort the N heights, and return index N // 2.

#used the same code as the greg & array one despite this one being super simple. just did a few 5-10s changes 
n,m = map(int,input().split())
a = [0]*(n+2)
ops = []
op_cnt = [0]*(m+2)
for i in range(m):
    l,r = map(int,input().split())
    ops.append((l,r,1))


op_cnt[1]+=1
op_cnt[m+1]-=1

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
ans.sort()
print(ans[n//2])
