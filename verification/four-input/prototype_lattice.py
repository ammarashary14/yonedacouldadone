from fractions import Fraction
from itertools import product
import sys, math, time
import mpmath as mp
import sympy as sp
import sympy.polys.matrices.lll as lll

def exact_floor(x):
    return int(x.numerator // x.denominator)
lll.mfloor=exact_floor

def dyadic(x):
    sign, man, shift, prec=x
    return (-1 if sign else 1)*Fraction(man)*Fraction(2)**shift
def approx(i):
    lo,hi=[dyadic(x) for x in i._mpi_]
    z=math.floor((lo+hi)/2+Fraction(1,2))
    assert max(hi-z,z-lo)<1
    return z
degree=int(sys.argv[1]); b=int(sys.argv[2]); mp.iv.prec=b+120
ii=mp.iv.mpc(0,1); t=mp.iv.mpf(2)**(mp.iv.mpf(1)/3)
q=mp.iv.exp(mp.iv.pi); c=mp.iv.exp((1+ii)*mp.iv.pi*t); e=mp.iv.exp((1+ii)*mp.iv.pi*t**2)
powers=[x for x in product(range(degree+1),repeat=4) if sum(x)<=degree]
N=len(powers); A=sp.eye(N).row_join(sp.zeros(N,2))
for j,(i0,i1,i2,i3) in enumerate(powers):
    r=(2**b)*(mp.iv.pi**i0)*(q**i1)*(c**i2)*(e**i3)
    A[j,N]=approx(r.real); A[j,N+1]=approx(r.imag)
st=time.time(); R,U=A.lll_transform(); print('dim',N,'lll secs',time.time()-st,flush=True)
assert U*A==R and abs(U.det())==1
# Exact fraction-free Bareiss leading principal minors
G=(R*R.T).tolist(); prev=sp.Integer(1); di=[]
for j in range(N):
    p=G[j][j]; assert p>0; di.append(sp.Rational(p,prev))
    for k in range(j+1,N):
        for l in range(j+1,N):
            num=G[k][l]*p-G[k][j]*G[j][l]
            v,rem=divmod(num,prev); assert not rem; G[k][l]=v
    prev=p
minimum=min(di); H=math.isqrt(int(minimum)//(2*N*N+N))-1
print('degree, precision, lb sqrt floor, H',degree,b,math.isqrt(int(minimum)),H,flush=True)
