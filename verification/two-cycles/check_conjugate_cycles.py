"""Interval and integer certificate for bounded polynomial relations on conjugate two-cycles."""
from bisect import bisect_left
from fractions import Fraction
from mpmath import iv

iv.prec = 250
scale = 1 << 100

def phase(x):
    y = iv.sqrt(iv.exp(2*x) - x*x)
    return y + iv.atan2(y, x)

def dyadic(v):
    sign, man, exp, _ = v
    return Fraction((-1 if sign else 1)*man) * Fraction(2)**exp

def roots(stop):
    k = 1
    while True:
        target = 2*k*iv.pi
        at_stop = phase(iv.mpf(stop)) - target
        if at_stop < 0:
            return
        assert at_stop > 0
        lo, hi = 0, stop << 140
        while hi-lo > 1:
            mid = (lo+hi)//2
            delta = phase(iv.mpf(mid) / (1 << 140)) - target
            if delta < 0:
                lo=mid
            else:
                assert delta>0
                hi=mid
        yield iv.mpf([lo, hi]) / (1 << 140)
        k+=1

def sums(weights, height):
    result = [0]
    for w in weights:
        result = [x+i*w for x in result for i in range(-height,height+1)]
    return result

def minimum_abs(weights, height):
    middle = len(weights)//2
    ls = sums(weights[:middle],height)
    rs = sorted(sums(weights[middle:],height))
    # The central element of ls comes from the zero coefficient vector.
    # Remove precisely that vector on the right for this one left vector.
    j0=bisect_left(rs,0)
    assert rs[j0]==0
    nz=rs[:j0]+rs[j0+1:]
    best = None
    for i,v in enumerate(ls):
        table = nz if i==len(ls)//2 else rs
        j=bisect_left(table,-v)
        for t in table[max(0,j-1):j+1]:
            m=abs(v+t)
            best=m if best is None else min(m,best)
    return best

def certify(d,h,stop):
    assert stop >= max(d,h+2)
    assert iv.exp(stop)-1 > h*sum(stop**j for j in range(d+1))
    smallest = None
    count=0
    for x in roots(stop):
        count+=1
        terms=[x**i*iv.exp(j*x) for j in range(d+1) for i in range(d+1-j)]
        centres=[]
        width=0
        for t in terms:
            lo,hi=[dyadic(u)*scale for u in t._mpi_]
            a,b=lo.__floor__(),hi.__ceil__()
            m=(a+b)//2
            centres.append(m)
            width+=h*max(b-m,m-a)
        bound = minimum_abs(centres,h)-width
        assert bound>0,(count,d,h,bound)
        smallest=bound if smallest is None else min(smallest,bound)
    print(d,h,stop,count,'lower-bound-on-initial-segment',float(Fraction(smallest,scale)),flush=True)

if __name__=='__main__':
    certify(2,4,6)
    certify(3,2,7)
