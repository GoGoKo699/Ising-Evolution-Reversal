"""Count Fourier supports by unordered query tuples."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations,combinations_with_replacement,product

def solve(n,q):
    X=list(product((-1,1),repeat=n))
    lab={x:x+tuple(i*j for i,j in combinations(x,2)) for x in X}
    groups=defaultdict(set)
    for h in combinations_with_replacement(X,q+1):
        groups[tuple(map(sum,zip(*(lab[x] for x in h))))].update(h)
    S=max(groups.values(),key=len)
    K=len(S)
    d=len(X)
    assert K<=2**q
    assert (K==2**q)==(q in (0,1,3))
    def mul(a,x):
        return tuple(i*j for i,j in zip(a,x))
    h={a:Fraction(sum(mul(a,x) in S for x in S),K) for a in X}
    assert sum(h.values())/d==Fraction(K,d)
    return 1-Fraction(K,d)

for n in range(1,5):
    print(n,"errors",[str(solve(n,q)) for q in range(n+1)])
assert solve(2,2)==Fraction(1,4)
assert solve(3,3)==0
