# Problem: Alternating String (Codeforces 2008E)
# Link: https://codeforces.com/contest/2008/problem/E
# Summary: Make string alternating (even/odd indices equal) with min changes; if n is odd, delete 1 char first.
# Trick: Odd n -> track prefix/suffix parity counts for even/odd indices independently.

t = int(input())

for _ in range(t):
    n = int(input())
    #n>=1
    if n==1:
        s = input()
        print(1)
        continue
    even = [[0]*26 for _ in range(n+1)]
    odd = [[0]*26 for _ in range(n+1)]
    s = input()

    for i in range(n):
        ch = s[i]
        val = ord(ch)-ord('a')
        if i%2==0:
            even[i+1][val]+=1
        else:
            odd[i+1][val]+=1
    for i in range(1,n+1):
        for j in range(26):
            even[i][j]+=even[i-1][j]
            odd[i][j]+=odd[i-1][j]

    if n%2==0:
        emax = max(even[n])
        omax = max(odd[n])
        ans = n//2 - emax + n//2 - omax
    else:
        ans = n #deletion
        e = [0]*26
        o = [0]*26
        for i in range(n):
            best_even = 0
            best_odd = 0
            for j in range(26):
                ee = even[i][j] + odd[n][j]-odd[i+1][j]
                oo = odd[i][j] + even[n][j]-even[i+1][j]
                best_even = max(ee,best_even)
                best_odd = max(oo,best_odd)

            temp = n//2 - best_even + n//2 - best_odd
            ans = min(ans,temp+1)
    print(ans)
        
