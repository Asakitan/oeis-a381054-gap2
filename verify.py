from math import isqrt

expected=(6,10,12,15,15,18,20,20,20,24,22,24,26,28,30,30,30,30,30,30,35,33,30,36,30)
gaps=[]
for k in range(1,26):
    N=60*k
    d=max(i for i in range(1,isqrt(N)+1) if N%i==0)
    assert d==expected[k-1]
    gaps.append(isqrt(N//d)-isqrt(d))
assert 2 not in gaps[:-1] and gaps[-1]==2 and (isqrt(60)-2)**2==25
print("25 central divisor pairs checked; least k with c(60*k)=2:",gaps.index(2)+1)
