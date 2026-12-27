# Problem: The Meeting Place Cannot Be Changed (Codeforces 782B)
# Link: https://codeforces.com/contest/782/problem/B
# Summary: Given N friends on a 1D line at positions x_i with max speeds v_i, find the minimum time T for all of them to meet at a single point.
# Trick(1): Ternary search on position value. It will be monotonic on two segments pretty much. (decreasing & then increasing)
# Trick(2)/Standard approach: Binary search on real-valued time T; check feasibility in O(N) by verifying all reachable intervals [x_i - v_i*T, x_i + v_i*T] overlap, i.e., max(x_i - v_i*T) <= min(x_i + v_i*T).

n = int(input())
x = list(map(int,input().split()))
v = list(map(int,input().split()))

def time(pos):
    T = 0
    for i in range(n):
        d,s = x[i],v[i]
        dist = max(d-pos,pos-d)
        T = max(T,dist/s)
    return T 

left = min(x)
right = max(x)
leftT = time(left)
rightT = time(right)

while(left+0.000001<right):
    mid1 = left + (right-left)/3
    mid2 = left + ((right-left)*2)/3
    mid1T = time(mid1)
    mid2T = time(mid2)
    if mid2T< mid1T:
        left,leftT = mid1,mid1T
    elif mid2T>mid1T:
        right,rightT = mid2,mid2T
    else:
        left,leftT = mid1,mid1T
        right,rightT = mid2,mid2T

print(min(leftT,rightT))



