# Problem: Multiple of 2019 (AtCoder ABC 164 D)
# Link: https://atcoder.jp/contests/abc164/tasks/abc164_d
# Summary: Count substrings S[i..j] of a digit string (1-9, |S| <= 2e5) divisible by 2019.
# Trick: Suffix remainders mod 2019 right-to-left (gcd(10, 2019) = 1, so equal suffix mods -> valid substring).

s = input()
s = s[::-1]
n = len(s)
MOD = 2019
#rem = [0]*(n+1)
val = 0
cnt = [0]*MOD
cnt[0] = 1
ans = 0
extra = 1
for i in range(n):
    val+=extra*int(s[i])
    val%=MOD
    ans+=cnt[val]
    cnt[val]+=1
    extra*=10
    extra%=MOD

print(ans)
                   
