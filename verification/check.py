import itertools
from math import sqrt
import numpy as np
vectors=[]
for p in itertools.permutations(range(4)):
    P=np.eye(16).reshape((2,)*8).transpose(list(p)+[4,5,6,7])
    vectors.append(P.ravel()/4)
R=np.array(vectors)
vals=np.linalg.eigvalsh(R@R.T)
actual=(sum(np.sqrt(vals[vals>1e-12]))/24)**2
f=np.array([1,3,2])
m=np.array([5,3,1])
q=m*f/16
unrestricted=sum(np.sqrt(q*f*f/24))**2
local=sum(np.sqrt(q*f*np.minimum(f,m)/24))**2
assert abs(actual-unrestricted)<1e-12
assert abs(local-.4562330612)<1e-9
print(round(float(actual),6),round(float(local),6))
