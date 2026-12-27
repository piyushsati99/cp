# Problem: Magic Ship (Educational Codeforces Round 60, Problem C — 1117C)
# Link: https://codeforces.com/contest/1117/problem/C
# Summary: Find the minimum number of days to sail from (x1, y1) to (x2, y2) when a cyclic length-N wind pushes the ship daily and you can also move 1 unit in any direction each day.
# Trick: Binary search on the number of days K; compute the wind-only position after K days in O(1) via prefix sums (K // N full cycles + K % N remainder) and check if possible for ship to make K or less moves to reach xx,yy.

x,y = map(int,input().split())
xx,yy = map(int,input().split())
n = int(input())
s = input()

preX = [0]*(n+1)
preY = [0]*(n+1)

for i in range(n):
    #U,D,L,R
    preX[i+1] = preX[i] + (s[i]=='R') - (s[i] == 'L')
    preY[i+1] = preY[i] + (s[i]=='U') - (s[i] =='D')

tX,tY = preX[-1],preY[-1]
X,Y = xx-x, yy-y

lo = -1 #impossible
hi = 10**15 #if hi remains same, impossible. else possibility value = hi

def possible(d):
    #d = nq+r
    q= d//n
    r = d-n*q
    windx,windy = tX*q + preX[r], tY*q + preY[r]
    val = max(X-windx,windx-X) + max(Y-windy,windy-Y)
    return val<=d

while(lo+1<hi):
    mid = (lo+hi)//2
    if possible(mid):
        hi = mid
    else:
        lo = mid
if hi==10**15:
    print(-1)
else:
    print(hi)
