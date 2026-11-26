"""Exclude bounded integer polynomial relations via verified enclosures and a reduced lattice."""
from math import isqrt
from fractions import Fraction
import sys
import time
import json
from pathlib import Path
from sympy import Matrix, eye, ZZ, QQ
from sympy.polys.matrices import lll

# In some Python domain implementations math.floor on MPQ goes through float.
lll.mfloor = lambda q: q.numerator // q.denominator

def div_up(a,b):
    return -((-a)//b)

class Bounds:
    def __init__(self, bits):
        self.scale = 1 << bits
    def exact(self,k):
        return (k*self.scale, k*self.scale)
    def add(self,a,b):
        return (a[0]+b[0],a[1]+b[1])
    def neg(self,a):
        return (-a[1],-a[0])
    def times(self,a,k):
        return (min(k*a[0],k*a[1]), max(k*a[0],k*a[1]))
    def mul(self,a,b):
        vals = [u*v for u in a for v in b]
        return (min(vals)//self.scale, div_up(max(vals),self.scale))
    def divide(self,a,b):
        if b[1] < 0:
            return self.divide(self.neg(a),self.neg(b))
        assert b[0] > 0
        return (min(v*self.scale//w for v in a for w in b), max(div_up(v*self.scale,w) for v in a for w in b))
    def div_int(self,a,k):
        assert k>0
        return a[0]//k,div_up(a[1],k)
    def atan_inverse(self,n):
        partial=self.exact(0)
        denom_power=n
        for j in range(self.scale.bit_length()):
            term=self.div_int(self.exact(1),denom_power*(2*j+1))
            new=self.add(partial,self.times(term,(-1)**j))
            if term[1]<=1:
                return min(partial[0],new[0]), max(partial[1],new[1])
            partial=new
            denom_power*=n*n
        raise AssertionError('arctangent cutoff')
    def sincos(self,x,odd):
        s=self.scale
        assert 0<x[0]<=x[1] and x[1]*x[1] < 2*s*s
        x2=self.mul(x,x)
        term=x if odd else self.exact(1)
        partial=self.exact(0)
        for j in range(s.bit_length()):
            n=2*j+int(odd)
            new=self.add(partial,self.times(term,(-1)**j))
            if term[1]<=1:
                return min(partial[0],new[0]), max(partial[1],new[1])
            partial=new
            term=self.div_int(self.mul(term,x2),(n+1)*(n+2))
        raise AssertionError('Taylor cutoff')
    def constants(self):
        s=self.scale
        pi=self.add(self.times(self.atan_inverse(5),16),self.times(self.atan_inverse(239),-4))
        r=isqrt(2*s*s)
        alpha=(r-s,r+1-s)
        u=self.mul(pi,alpha)
        t=self.divide(self.sincos(u,True), self.sincos(u,False))
        x=self.times(self.mul(pi,t),2)
        y=self.divide(self.times(x,4),self.add(self.exact(1),self.neg(self.mul(t,t))))
        return x,y
    def powers(self,x,n):
        p=[self.exact(1)]
        for k in range(n):
            p.append(self.mul(p[-1],x))
        return p

def scaled_monomials(degree,bits):
    b=Bounds(bits+140+5*degree)
    x,y=b.constants()
    powers_x,powers_y=b.powers(x,degree),b.powers(y,degree)
    monomials=[b.mul(powers_x[i-j],powers_y[j]) for i in range(degree+1) for j in range(i+1)]
    s=1<<bits
    rounded=[]
    for lo,hi in monomials:
        p=(lo*s+hi*s+b.scale)//(2*b.scale)
        assert 2*lo*s >= (2*p-1)*b.scale and 2*hi*s <= (2*p+1)*b.scale
        rounded.append(p)
    return rounded

def gram_min(basis):
    # Fraction-free elimination. The leading principal determinants of a
    # Gram matrix give the exact squared Gram-Schmidt lengths by ratios.
    gram=(basis*basis.T).tolist()
    old=1
    result=[]
    for i in range(len(gram)):
        det=int(gram[i][i])
        assert det>0
        result.append(Fraction(det,old))
        for j in range(i+1,len(gram)):
            for k in range(i+1,len(gram)):
                num=det*int(gram[j][k])-int(gram[j][i])*int(gram[i][k])
                assert num%old==0
                gram[j][k]=num//old
        old=det
    return min(result)

def run(degree,bits):
    started=time.monotonic()
    vals=scaled_monomials(degree,bits)
    size=len(vals)
    data=eye(size).row_join(Matrix(vals))
    print('start',degree,bits,flush=True)
    # A gradual precision increase keeps the exact LLL intermediates small.
    T=eye(size)
    steps=list(range(24,bits,28))+[bits]
    for k in steps:
        low=Matrix([v//(1<<(bits-k)) for v in vals])
        basis=T.row_join(T*low)
        R,U=basis.lll_transform(delta=QQ(3,4))
        T=U*T
    B=T*data
    assert B==R and abs(T.det(method='domain-ge'))==1
    g=gram_min(B)
    # ||(a,sum a_i p_i)||^2 <= (s+s^2/4) H^2 for any true relation.
    # The input unit error here is bounded by 1/2, including the constant.
    limit=div_up(4*g.numerator,g.denominator*size*(size+4))-1
    H=isqrt(limit)
    assert Fraction(size*(size+4)*H*H,4)<g
    folder=Path(__file__).resolve().parent
    cert={'degree':degree,'bits':bits,'H':str(H),'m':size,'gram_min':[str(g.numerator),str(g.denominator)],'basis_transform':[[str(v) for v in row] for row in T.tolist()],'rounded':list(map(str,vals))}
    (folder/f'cert-{degree}-{bits}.json').write_text(json.dumps(cert))
    print('done',degree,'H',H,'seconds',round(time.monotonic()-started,2),flush=True)
if __name__=='__main__':
    run(*map(int,sys.argv[1:3]))
