from fractions import Fraction as F
from math import sqrt
def parts(n,b):
    if not n:yield ()
    for j in range(1,min(b,n)+1):
        for q in parts(n-j,j):yield (j,)+q
from math import factorial,prod
for n in range(2,10):
    for d in range(2,8):
        H=factorial(n)
        P=A=B=0
        for q in parts(n,n):
            if len(q)>d:continue
            boxes=[(i,j) for i,l in enumerate(q) for j in range(l)]
            hook=prod(q[i]-j+sum(l>j for l in q[i+1:]) for i,j in boxes)
            f=H//hook
            m=prod(d+j-i for i,j in boxes)//hook
            p=F(f*m,d**n)
            P+=p
            A+=sqrt(p*min(f*m,f*f)/H)
            B+=sqrt(p*f*min(f,m)/H)
        assert P==1 and abs(A-B)<1e-12 and A*A<=min(1,d**n/H)+1e-10
        if (n,d)==(3,2):assert abs(A*A-.75)<1e-12
print('Sector sum, dimension caps and three-pair value OK')
