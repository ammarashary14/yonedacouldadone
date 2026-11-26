"""Independent MPFI and exact LDL verification of a stored certificate."""
import ctypes as C
import json
from fractions import Fraction as F
from pathlib import Path
import sys
from sympy import Matrix

mpfi=C.CDLL('libmpfi.so.0')
mpfr=C.CDLL('libmpfr.so.6')
void=C.c_void_p
def bind(lib,name,args,returns=C.c_int):
    f=getattr(lib,name)
    f.argtypes=args
    f.restype=returns
for n,types in [('init2',[void,C.c_long]),('set_ui',[void,C.c_ulong]),('const_pi',[void]),('sqrt',[void,void]),('tan',[void,void]),('mul',[void,void,void]),('mul_ui',[void,void,C.c_ulong]),('mul_2si',[void,void,C.c_long]),('get_left',[void,void]),('get_right',[void,void]),('clear',[void])]:
    bind(mpfi,'mpfi_'+n,types,None if n in ['init2','clear'] else C.c_int)
for n,types in [('init2',[void,C.c_long]),('set_str',[void,C.c_char_p,C.c_int,C.c_int]),('cmp',[void,void]),('clear',[void])]:
    bind(mpfr,'mpfr_'+n,types,None if n in ['init2','clear'] else C.c_int)
def check(path):
    rec=json.loads(Path(path).read_text())
    d,k=rec['degree'],rec['bits']
    precision=k+256
    intervals=[]
    def interval():
        a=C.create_string_buffer(256);mpfi.mpfi_init2(a,precision);intervals.append(a);return a
    floats=[]
    def point():
        a=C.create_string_buffer(128);mpfr.mpfr_init2(a,precision);floats.append(a);return a
    pi,sqrt2,one,angle=interval(),interval(),interval(),interval()
    mpfi.mpfi_const_pi(pi);mpfi.mpfi_set_ui(sqrt2,2);mpfi.mpfi_sqrt(sqrt2,sqrt2);mpfi.mpfi_set_ui(one,1)
    mpfi.mpfi_mul(angle,pi,sqrt2)
    def candidate(n):
        t=interval();mpfi.mpfi_mul_ui(t,angle,n);mpfi.mpfi_tan(t,t)
        mpfi.mpfi_mul(t,t,pi);mpfi.mpfi_mul_ui(t,t,2*n)
        return t
    x,y=candidate(1),candidate(2)
    vals=list(map(int,rec['rounded']))
    lower,upper,ref=point(),point(),point()
    for (i,j),rounded in zip(((s-j,j) for s in range(d+1) for j in range(s+1)),vals,strict=True):
        mon=interval();mpfi.mpfi_set_ui(mon,1)
        for _ in range(i): mpfi.mpfi_mul(mon,mon,x)
        for _ in range(j): mpfi.mpfi_mul(mon,mon,y)
        mpfi.mpfi_mul_2si(mon,mon,k+1)
        mpfi.mpfi_get_left(lower,mon);mpfi.mpfi_get_right(upper,mon)
        for bound,q,sgn in [(lower,2*rounded-1,1),(upper,2*rounded+1,-1)]:
            assert mpfr.mpfr_set_str(ref,str(q).encode(),10,0)==0
            assert sgn*mpfr.mpfr_cmp(bound,ref)>=0
    for v in intervals:mpfi.mpfi_clear(v)
    for v in floats:mpfr.mpfr_clear(v)
    T=Matrix([[int(v) for v in row] for row in rec['basis_transform']]);m=T.rows
    assert abs(T.det(method='domain-ge'))==1 and m==len(vals)==rec['m'] and m==(d+1)*(d+2)//2
    B=T.row_join(T*Matrix(vals))
    # Rational LDL of BB*: each diagonal is a squared Gram-Schmidt length.
    G=(B*B.T).tolist();L=[[F(0) for _ in range(m)] for i in range(m)];D=[]
    H=int(rec['H'])
    for i in range(m):
        L[i][i]=1
        for j in range(i):
            L[i][j]=(int(G[i][j])-sum(L[i][h]*L[j][h]*D[h] for h in range(j)))/D[j]
        D.append(F(int(G[i][i]))-sum(L[i][h]**2*D[h] for h in range(i)))
        assert D[-1]>F(m*(m+4)*H**2,4)
    assert min(D)==F(*map(int,rec['gram_min']))
    print('verified',d,k,H,flush=True)
if __name__=='__main__':
    for item in sys.argv[1:]: check(item)
