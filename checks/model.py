"""Rational controls for the section and the Schur complement."""
from fractions import Fraction as F
from itertools import product
for m in range(1,257):
    x,y=F(1,2**m),F(1)
    for _ in range(m):
        x,y=2*x,y/2
    assert (x,y)==(1,F(1,2**m))
    assert ((x-1)**2-y+F(2,2**m),x)==(F(1,2**m),1)
for b,v,k,c in product(range(-4,5),range(1,5),range(1,5),range(-3,4)):
    b,v,k,c=F(b,8),F(v,16),F(k,16),F(c,32)
    D=(1-v-b*b/4)*(1-k)-c*c
    assert D>0
    # determinant on the direction of b and the two vertical coordinates
    det=(1-v)*(1-k)-c*c-b*b*(1-k)/4
    assert det/D==1
print("256 scaled returns and 1008 determinant checks passed")
