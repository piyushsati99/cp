# Problem: Irreducible Anagrams (Codeforces 1291D)
# Link: https://codeforces.com/contest/1291/problem/D
# Summary: Given string s and queries [l, r], determine if substring s[l..r] has at least one irreducible anagram.
# Trick: Using 26-char prefix sums, YES iff length == 1, endpoints differ (s[l] != s[r]), or substring has >= 3 distinct characters.

s = input()
n = len(s)
t = int(input())

pre = [[0]*26 for _ in range(n+1)]
for i in range(n):
    for aux in range(26):
        pre[i+1][aux] = pre[i][aux] 
    pre[i+1][ord(s[i])-ord('a')]+=1

for _ in range(t):
    l,r = map(int,input().split())
    if l==r:
        print("YES")
        continue
    l = l-1
    unique = 0
    aux = 0
    while(unique<=2 and aux<26):
        val = pre[r][aux]-pre[l][aux]
        if val:
            unique+=1
        aux+=1

    if unique>=3:
        print("YES")
    elif unique==2 and s[r-1]!=s[l]:
        print("YES")
    else:
        print("NO")
