from math import comb,ceil
from fractions import Fraction
for r in range(1,20):
    for t in range(101):
        f=Fraction(100-t,100)
        m=ceil(r*f)
        assert (m-1)<r*f<=m
        if m:
            for j in range(1,m+1):
                assert comb(r,j)*Fraction(comb(r-j,m-j),comb(r,m))==comb(m,j)
print('Subset extension and all rational step boundaries OK')
